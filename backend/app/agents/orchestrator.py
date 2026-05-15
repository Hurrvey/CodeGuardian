"""ReviewOrchestrator - Orchestrates the multi-agent review pipeline."""

import json
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.planner_agent import PlannerAgent
from app.agents.code_context_agent import CodeContextAgent
from app.agents.diff_analyzer_agent import DiffAnalyzerAgent
from app.agents.bug_hunter_agent import BugHunterAgent
from app.agents.security_agent import SecurityAgent
from app.agents.test_agent import TestAgent
from app.agents.reviewer_agent import ReviewerAgent
from app.schemas.agent import ReviewContext
from app.models.agent_trace import AgentTrace
from app.models.review_comment import ReviewComment
from app.models.quality_report import QualityReport
from app.models.review_task import ReviewTask
from app.models.audit_log import AuditLog
from app.core.logging import logger


class ReviewOrchestrator:
    """Orchestrates the sequential execution of all review agents."""

    def __init__(self):
        self.agents = [
            PlannerAgent(),
            CodeContextAgent(),
            DiffAnalyzerAgent(),
            BugHunterAgent(),
            SecurityAgent(),
            TestAgent(),
            ReviewerAgent(),
        ]

    async def run_review(self, context: ReviewContext, db: AsyncSession) -> dict:
        """Execute the full review pipeline.

        Args:
            context: Review context with PR information.
            db: Database session.

        Returns:
            Dictionary with review results summary.
        """
        logger.info(f"Starting review for PR #{context.pr_number} in {context.repo_owner}/{context.repo_name}")

        # Update review task status
        task = await db.get(ReviewTask, context.review_task_id)
        if task:
            task.status = "running"
            task.started_at = datetime.now(timezone.utc)
            await db.flush()

        # Run each agent sequentially
        for agent in self.agents:
            logger.info(f"  Running {agent.name}...")
            result = await agent.execute(context)

            # Store agent trace
            trace = AgentTrace(
                review_task_id=context.review_task_id,
                agent_name=agent.name,
                status=result.status,
                input_summary=json.dumps({"changed_files": context.changed_files}, ensure_ascii=False),
                output_summary=json.dumps(result.output, ensure_ascii=False)[:2000],
                latency_ms=result.latency_ms,
                tokens_used=result.tokens_used,
                error_message=result.error,
            )
            db.add(trace)

            # Store audit log
            audit = AuditLog(
                actor="system",
                action=f"agent_executed",
                resource_type="review_task",
                resource_id=str(context.review_task_id),
                repo=f"{context.repo_owner}/{context.repo_name}",
                metadata_json=json.dumps({
                    "agent": agent.name,
                    "status": result.status,
                    "latency_ms": result.latency_ms,
                    "tokens_used": result.tokens_used,
                }, ensure_ascii=False),
            )
            db.add(audit)

            # Feed output to context for next agents
            if result.status == "completed":
                context.agent_results[agent.name] = result.output

            await db.flush()

        # Extract review comments from ReviewerAgent
        reviewer_output = context.agent_results.get("ReviewerAgent", {})
        comments_data = reviewer_output.get("comments", [])
        test_suggestions = reviewer_output.get("test_suggestions", [])

        # Persist review comments
        for c in comments_data:
            comment = ReviewComment(
                review_task_id=context.review_task_id,
                file_path=c.get("file_path", "unknown"),
                line_number=c.get("line_number"),
                severity=c.get("severity", "medium"),
                category=c.get("category", "general"),
                confidence=c.get("confidence", 0.5),
                title=c.get("title", ""),
                body=c.get("body", ""),
                suggestion=c.get("suggestion", ""),
                verification=c.get("verification", ""),
                evidence=c.get("evidence", ""),
                classification=c.get("classification", "suggestion"),
                rule_id=c.get("rule_id"),
            )
            db.add(comment)

        # Calculate quality scores
        summary = reviewer_output.get("summary", {})
        high_count = summary.get("high_risk", 0)
        medium_count = summary.get("medium_risk", 0)
        low_count = summary.get("low_risk", 0)

        # Quality gate logic
        defect_score = max(0, 100 - high_count * 30 - medium_count * 10 - low_count * 3)
        security_score = max(0, 100 - high_count * 25 - medium_count * 15)
        test_score = max(0, 100 - len(test_suggestions) * 8) if test_suggestions else 60
        architecture_score = 85
        convention_score = 90

        quality_score = (
            defect_score * 0.3
            + security_score * 0.3
            + test_score * 0.2
            + architecture_score * 0.1
            + convention_score * 0.1
        )

        if high_count > 0 or quality_score < 70:
            gate_status = "fail"
        elif medium_count > 0 or quality_score < 85:
            gate_status = "conditional_pass"
        else:
            gate_status = "pass"

        # Check for high-risk modules requiring manual review
        is_high_risk = context.agent_results.get("PlannerAgent", {}).get("is_high_risk_module", False)
        if is_high_risk and gate_status != "fail":
            gate_status = "manual_review_required"

        # Persist quality report
        report = QualityReport(
            review_task_id=context.review_task_id,
            summary=f"审查完成。共发现 {len(comments_data)} 个问题，{len(test_suggestions)} 个测试建议。",
            quality_score=round(quality_score, 1),
            risk_count_high=high_count,
            risk_count_medium=medium_count,
            risk_count_low=low_count,
            must_fix_count=summary.get("must_fix", 0),
            suggestion_count=summary.get("suggestions", 0),
            manual_confirm_count=0,
            test_suggestion_count=len(test_suggestions),
            quality_gate_status=gate_status,
            defect_score=round(defect_score, 1),
            security_score=round(security_score, 1),
            test_score=round(test_score, 1),
            architecture_score=architecture_score,
            convention_score=convention_score,
        )
        db.add(report)

        # Update review task
        if task:
            task.status = "completed"
            task.quality_score = round(quality_score, 1)
            task.risk_level = "high" if high_count > 0 else ("medium" if medium_count > 0 else "low")
            task.change_summary = context.agent_results.get("DiffAnalyzerAgent", {}).get("change_summary", "")
            task.finished_at = datetime.now(timezone.utc)

        await db.flush()

        logger.info(f"Review completed for PR #{context.pr_number}. Score: {quality_score:.1f}, Gate: {gate_status}")

        return {
            "review_task_id": context.review_task_id,
            "quality_score": round(quality_score, 1),
            "quality_gate_status": gate_status,
            "total_comments": len(comments_data),
            "total_test_suggestions": len(test_suggestions),
        }
