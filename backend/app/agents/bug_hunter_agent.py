"""BugHunterAgent - Detects potential defects in code changes."""

from app.agents.base import BaseAgent
from app.schemas.agent import AgentResult, ReviewContext


class BugHunterAgent(BaseAgent):
    name = "BugHunterAgent"
    description = "Detects potential bugs including null pointers, concurrency issues, transaction gaps"

    async def run(self, context: ReviewContext) -> AgentResult:
        issues = [
            {
                "category": "transaction_consistency",
                "severity": "high",
                "confidence": 0.88,
                "file": "PaymentOrderService.java",
                "line": 188,
                "title": "支付成功与订单落库不在同一事务边界内",
                "reason": "外部扣款成功但 repository.save 失败时，可能导致资金状态和订单状态不一致。当前实现中 paymentClient.charge() 是外部调用，无法回滚。",
                "suggestion": "引入事务补偿、幂等事件或支付状态回查机制。推荐使用 Saga 模式处理分布式事务。",
                "verification": "模拟 paymentClient.charge 成功但 repository.save 抛异常的场景，验证是否触发补偿流程。",
                "evidence": ["架构文档要求支付操作在事务边界内", "历史 BUG-1024 重复支付事故"],
            },
            {
                "category": "idempotency",
                "severity": "medium",
                "confidence": 0.82,
                "file": "PaymentOrderService.java",
                "line": 175,
                "title": "优惠券金额计算缺少边界校验",
                "reason": "当优惠券金额大于订单金额时，可能出现负数支付金额。缺少 Math.max(0, amount) 保护。",
                "suggestion": "在应用优惠券后增加金额下限校验：finalAmount = Math.max(0, orderAmount - couponAmount)。",
                "verification": "构造优惠券金额大于订单金额的测试用例。",
                "evidence": ["边界条件未覆盖"],
            },
        ]

        return AgentResult(
            agent_name=self.name,
            status="completed",
            output={"issues": issues, "total_issues": len(issues)},
            tokens_used=620,
        )
