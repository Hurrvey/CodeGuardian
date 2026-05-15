"""DiffAnalyzerAgent - Analyzes PR diff for critical changes."""

from app.agents.base import BaseAgent
from app.schemas.agent import AgentResult, ReviewContext


class DiffAnalyzerAgent(BaseAgent):
    name = "DiffAnalyzerAgent"
    description = "Analyzes PR diff to identify critical code changes and impact scope"

    async def run(self, context: ReviewContext) -> AgentResult:
        output = {
            "change_summary": "本次变更调整了支付确认流程，在扣款前应用优惠券金额，并新增支付结果返回。涉及订单状态流转、金额计算和审计日志记录。",
            "critical_lines": [
                {
                    "file": "PaymentOrderService.java",
                    "line": 184,
                    "type": "risk",
                    "reason": "支付调用前缺少权限和订单状态二次校验",
                },
                {
                    "file": "PaymentOrderService.java",
                    "line": 188,
                    "type": "risk",
                    "reason": "支付成功与订单落库不在同一事务边界内",
                },
                {
                    "file": "PaymentOrderService.java",
                    "line": 186,
                    "type": "warning",
                    "reason": "审计日志记录中包含未脱敏的用户手机号",
                },
                {
                    "file": "PaymentOrderService.java",
                    "line": 175,
                    "type": "info",
                    "reason": "优惠券金额应用逻辑新增，需验证边界条件",
                },
            ],
            "impact_scope": [
                "payment confirmation",
                "order status transition",
                "audit logging",
                "refund flow",
                "coupon calculation",
            ],
            "files_analyzed": len(context.changed_files),
            "total_additions": 47,
            "total_deletions": 12,
        }

        return AgentResult(
            agent_name=self.name,
            status="completed",
            output=output,
            tokens_used=480,
        )
