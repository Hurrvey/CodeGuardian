"""CodeContextAgent - RAG-based context retrieval for review."""

from app.agents.base import BaseAgent
from app.schemas.agent import AgentResult, ReviewContext


class CodeContextAgent(BaseAgent):
    name = "CodeContextAgent"
    description = "Retrieves relevant code, docs, and historical context via RAG"

    async def run(self, context: ReviewContext) -> AgentResult:
        # In MVP, return mock context relevant to the payment-service example
        contexts = [
            {
                "type": "architecture_doc",
                "title": "Payment Service Architecture",
                "snippet": "支付服务采用事件驱动架构，所有支付操作必须在事务边界内完成，并通过补偿机制确保最终一致性。",
                "source": "docs/payment-architecture.md",
                "relevance_score": 0.91,
            },
            {
                "type": "coding_standard",
                "title": "安全编码规范 - 权限校验",
                "snippet": "所有涉及资金操作的接口必须在业务逻辑执行前进行用户身份、角色、资源归属三重校验。",
                "source": "docs/security-coding-standard.md",
                "relevance_score": 0.89,
            },
            {
                "type": "incident_report",
                "title": "INC-219: 越权支付事故复盘",
                "snippet": "2024-03 因支付接口缺少订单归属校验，导致用户A可以代用户B完成支付。修复方案：在charge()前增加owner校验。",
                "source": "incidents/INC-219.md",
                "relevance_score": 0.87,
            },
            {
                "type": "historical_bug",
                "title": "BUG-1024: 重复支付",
                "snippet": "订单状态未做幂等校验，导致重复扣款。已通过幂等键+状态机修复。",
                "source": "bugs/BUG-1024.md",
                "relevance_score": 0.84,
            },
            {
                "type": "api_definition",
                "title": "PaymentClient.charge() 接口定义",
                "snippet": "charge(orderId, amount, currency, idempotencyKey) -> PaymentResult. 幂等键为必传参数。",
                "source": "api/payment-client.yaml",
                "relevance_score": 0.82,
            },
        ]

        return AgentResult(
            agent_name=self.name,
            status="completed",
            output={"contexts": contexts, "total_retrieved": len(contexts)},
            tokens_used=320,
        )
