"""ReviewerAgent - Synthesizes all agent results into structured review comments."""

from app.agents.base import BaseAgent
from app.schemas.agent import AgentResult, ReviewContext


class ReviewerAgent(BaseAgent):
    name = "ReviewerAgent"
    description = "Synthesizes all agent findings into structured, actionable review comments"

    async def run(self, context: ReviewContext) -> AgentResult:
        # Gather findings from previous agents
        bug_issues = context.agent_results.get("BugHunterAgent", {}).get("issues", [])
        security_findings = context.agent_results.get("SecurityAgent", {}).get("security_findings", [])
        test_suggestions = context.agent_results.get("TestAgent", {}).get("test_suggestions", [])

        comments = []

        # Convert security findings to review comments
        for finding in security_findings:
            comments.append({
                "file_path": finding.get("file", "unknown"),
                "line_number": finding.get("line"),
                "severity": finding.get("severity", "medium"),
                "category": finding.get("category", "security"),
                "confidence": finding.get("confidence", 0.5),
                "title": finding.get("title", "Security Issue"),
                "body": finding.get("reason", ""),
                "suggestion": finding.get("fix", ""),
                "verification": "\n".join(finding.get("test_cases", [])),
                "evidence": ", ".join(finding.get("evidence", [])),
                "classification": "must_fix" if finding.get("severity") == "high" else "suggestion",
                "rule_id": next((e.split(" ")[1] for e in finding.get("evidence", []) if e.startswith("命中规则")), None),
            })

        # Convert bug findings to review comments
        for issue in bug_issues:
            comments.append({
                "file_path": issue.get("file", "unknown"),
                "line_number": issue.get("line"),
                "severity": issue.get("severity", "medium"),
                "category": issue.get("category", "defect"),
                "confidence": issue.get("confidence", 0.5),
                "title": issue.get("title", "Potential Bug"),
                "body": issue.get("reason", ""),
                "suggestion": issue.get("suggestion", ""),
                "verification": issue.get("verification", ""),
                "evidence": ", ".join(issue.get("evidence", [])),
                "classification": "must_fix" if issue.get("severity") == "high" else "suggestion",
                "rule_id": None,
            })

        # Generate overall summary
        high_count = sum(1 for c in comments if c["severity"] == "high")
        medium_count = sum(1 for c in comments if c["severity"] == "medium")
        low_count = sum(1 for c in comments if c["severity"] == "low")

        summary = {
            "total_comments": len(comments),
            "high_risk": high_count,
            "medium_risk": medium_count,
            "low_risk": low_count,
            "must_fix": sum(1 for c in comments if c["classification"] == "must_fix"),
            "suggestions": sum(1 for c in comments if c["classification"] == "suggestion"),
            "test_suggestions_count": len(test_suggestions),
        }

        return AgentResult(
            agent_name=self.name,
            status="completed",
            output={
                "comments": comments,
                "summary": summary,
                "test_suggestions": test_suggestions,
            },
            tokens_used=350,
        )
