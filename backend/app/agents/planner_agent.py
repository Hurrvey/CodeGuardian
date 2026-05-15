"""PlannerAgent - Decomposes a PR review into execution steps."""

from app.agents.base import BaseAgent
from app.schemas.agent import AgentResult, ReviewContext


class PlannerAgent(BaseAgent):
    name = "PlannerAgent"
    description = "Analyzes PR metadata and creates a review execution plan"

    async def run(self, context: ReviewContext) -> AgentResult:
        # Determine risk focus areas based on changed files
        risk_focus = []
        for f in context.changed_files:
            fl = f.lower()
            if any(kw in fl for kw in ["payment", "order", "settlement", "refund"]):
                risk_focus.extend(["payment_amount_calculation", "order_status_transition", "transaction_consistency"])
            if any(kw in fl for kw in ["auth", "permission", "security", "login"]):
                risk_focus.extend(["permission_check", "authentication"])
            if any(kw in fl for kw in ["user", "profile", "privacy"]):
                risk_focus.extend(["pii_logging", "data_privacy"])

        if not risk_focus:
            risk_focus = ["general_code_quality"]

        plan = {
            "steps": [
                "generate_change_summary",
                "identify_impact_files",
                "retrieve_context",
                "match_rules",
                "analyze_defects",
                "scan_security",
                "evaluate_tests",
                "generate_review_comments",
                "generate_quality_report",
            ],
            "risk_focus": list(set(risk_focus)),
            "changed_files_count": len(context.changed_files),
            "is_high_risk_module": any(
                kw in f.lower()
                for f in context.changed_files
                for kw in ["payment", "auth", "permission", "risk", "privacy", "order", "settlement", "refund"]
            ),
        }

        return AgentResult(
            agent_name=self.name,
            status="completed",
            output=plan,
            tokens_used=150,
        )
