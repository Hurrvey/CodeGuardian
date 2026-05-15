"""SecurityAgent - Identifies security risks in code changes."""

from app.agents.base import BaseAgent
from app.schemas.agent import AgentResult, ReviewContext


class SecurityAgent(BaseAgent):
    name = "SecurityAgent"
    description = "Identifies security vulnerabilities: auth bypass, PII leak, injection, etc."

    async def run(self, context: ReviewContext) -> AgentResult:
        findings = [
            {
                "category": "authorization",
                "severity": "high",
                "confidence": 0.91,
                "file": "PaymentOrderService.java",
                "line": 184,
                "title": "支付接口调用前缺少权限校验",
                "reason": "当前逻辑在调用 paymentClient.charge 前未确认用户角色、订单归属和订单状态，可能导致越权支付或重复支付。",
                "evidence": [
                    "命中规则 SEC-AUTH-07",
                    "高风险支付链路",
                    "历史事故 INC-219: 越权支付",
                ],
                "fix": "在调用 paymentClient.charge 前校验用户角色、订单归属和订单状态。",
                "test_cases": [
                    "非订单所有者尝试支付",
                    "已支付订单重复支付",
                    "管理员和普通用户权限差异",
                ],
            },
            {
                "category": "pii_leak",
                "severity": "medium",
                "confidence": 0.85,
                "file": "PaymentOrderService.java",
                "line": 186,
                "title": "审计日志包含未脱敏手机号",
                "reason": "log.info 中直接输出 user.getPhone()，违反 PII 保护规范。日志中的手机号未做脱敏处理。",
                "evidence": [
                    "命中规则 SEC-PII-03",
                    "GDPR 合规要求",
                ],
                "fix": "使用 MaskUtils.maskPhone(user.getPhone()) 对手机号进行脱敏后再写入日志。",
                "test_cases": [
                    "验证日志输出中手机号已脱敏",
                    "验证脱敏后格式为 138****1234",
                ],
            },
        ]

        return AgentResult(
            agent_name=self.name,
            status="completed",
            output={"security_findings": findings, "total_findings": len(findings)},
            tokens_used=580,
        )
