"""CodeGuardian - Core Configuration"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    APP_ENV: str = "development"
    DATABASE_URL: str = "postgresql+asyncpg://codeguardian:codeguardian@postgres:5432/codeguardian"
    REDIS_URL: str = "redis://redis:6379/0"
    QDRANT_URL: str = "http://qdrant:6333"

    # LLM
    LLM_PROVIDER: str = "mock"
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_MODEL: str = "gpt-4o"
    ANTHROPIC_API_KEY: Optional[str] = None
    ANTHROPIC_MODEL: str = "claude-sonnet-4-20250514"

    # GitHub
    GITHUB_APP_ID: Optional[str] = None
    GITHUB_PRIVATE_KEY: Optional[str] = None
    GITHUB_WEBHOOK_SECRET: Optional[str] = None
    GITHUB_TOKEN: Optional[str] = None

    # GitLab
    GITLAB_TOKEN: Optional[str] = None
    GITLAB_WEBHOOK_SECRET: Optional[str] = None

    # Feature Flags
    ENABLE_GIT_WRITEBACK: bool = False
    ENABLE_MOCK_REVIEW: bool = True

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
