"""BaseAgent - Abstract base class for all review agents."""

from abc import ABC, abstractmethod
from app.schemas.agent import AgentResult, ReviewContext
import time


class BaseAgent(ABC):
    """Base class for all CodeGuardian agents."""

    name: str = "base_agent"
    description: str = "Base agent"

    @abstractmethod
    async def run(self, context: ReviewContext) -> AgentResult:
        """Execute the agent's review logic.

        Args:
            context: The review context containing PR info and previous agent results.

        Returns:
            AgentResult with the agent's findings.
        """
        raise NotImplementedError

    async def execute(self, context: ReviewContext) -> AgentResult:
        """Wrapper that handles timing and error catching."""
        start = time.time()
        try:
            result = await self.run(context)
            result.latency_ms = int((time.time() - start) * 1000)
            return result
        except Exception as e:
            latency = int((time.time() - start) * 1000)
            return AgentResult(
                agent_name=self.name,
                status="failed",
                error=str(e),
                latency_ms=latency,
            )
