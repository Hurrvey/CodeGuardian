"""LLM Provider - Unified interface for LLM access."""

from abc import ABC, abstractmethod
from typing import Optional


class LLMProvider(ABC):
    """Abstract base class for LLM providers."""

    @abstractmethod
    async def complete(self, prompt: str, system: Optional[str] = None, temperature: float = 0.3) -> str:
        """Generate a completion from the LLM.

        Args:
            prompt: The user prompt.
            system: Optional system prompt.
            temperature: Sampling temperature.

        Returns:
            Generated text response.
        """
        raise NotImplementedError


class MockLLMProvider(LLMProvider):
    """Mock LLM provider for MVP testing without real API keys."""

    async def complete(self, prompt: str, system: Optional[str] = None, temperature: float = 0.3) -> str:
        return "[MockLLM] This is a mock response. Configure a real LLM provider for actual analysis."


def get_llm_provider(provider_name: str = "mock") -> LLMProvider:
    """Factory function to get the appropriate LLM provider."""
    if provider_name == "mock":
        return MockLLMProvider()
    else:
        return MockLLMProvider()
