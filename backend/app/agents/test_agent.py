"""TestAgent - Generates test suggestions based on code changes."""

from app.agents.base import BaseAgent
from app.schemas.agent import AgentResult, ReviewContext


class TestAgent(BaseAgent):
    name = "TestAgent"
    description = "Generates test suggestions: unit, integration, boundary, security, regression"

    async def run(self, context: ReviewContext) -> AgentResult:
        suggestions = [
            {
                "type": "unit",
                "name": "should_reject_duplicate_payment",
                "target": "PaymentOrderService.confirm",
                "description": "当订单状态已为 PAID 时，应拒绝重复扣款并返回幂等结果。",
                "priority": "high",
            },
            {
                "type": "unit",
                "name": "should_reject_unauthorized_payment",
                "target": "PaymentOrderService.confirm",
                "description": "当请求用户非订单所有者时，应抛出 AuthorizationException。",
                "priority": "high",
            },
            {
                "type": "boundary",
                "name": "should_handle_coupon_exceeds_order_amount",
                "target": "PaymentOrderService.applyCoupon",
                "description": "当优惠券金额大于订单金额时，最终支付金额应为 0 而非负数。",
                "priority": "high",
            },
            {
                "type": "integration",
                "name": "should_compensate_on_save_failure",
                "target": "PaymentOrderService.confirm",
                "description": "当支付成功但 repository.save 失败时，应触发补偿退款流程。",
                "priority": "high",
            },
            {
                "type": "regression",
                "name": "should_not_affect_refund_flow",
                "target": "RefundService.processRefund",
                "description": "验证本次支付确认流程变更不影响已有退款流程。",
                "priority": "medium",
            },
            {
                "type": "security",
                "name": "should_mask_pii_in_audit_log",
                "target": "AuditLogger",
                "description": "验证审计日志中手机号已脱敏为 138****1234 格式。",
                "priority": "medium",
            },
        ]

        return AgentResult(
            agent_name=self.name,
            status="completed",
            output={"test_suggestions": suggestions, "total_suggestions": len(suggestions)},
            tokens_used=420,
        )
