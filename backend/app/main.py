"""CodeGuardian - FastAPI Application Entry Point"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import init_db
from app.core.logging import logger
from app.api.routes_reviews import router as reviews_router
from app.api.routes_reports import router as reports_router
from app.api.routes_agents import router as agents_router
from app.api.routes_webhooks import router as webhooks_router
from app.api.routes_policies import router as policies_router
from app.api.routes_audit import router as audit_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown events."""
    logger.info("🛡️  CodeGuardian starting up...")
    logger.info(f"   Environment: {settings.APP_ENV}")
    logger.info(f"   LLM Provider: {settings.LLM_PROVIDER}")
    logger.info(f"   Mock Review: {'enabled' if settings.ENABLE_MOCK_REVIEW else 'disabled'}")

    await init_db()
    logger.info("   Database initialized")

    yield

    logger.info("🛡️  CodeGuardian shutting down...")


app = FastAPI(
    title="CodeGuardian",
    description="企业级智能代码审查与研发质量治理 Agent 系统",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(reviews_router, prefix="/api", tags=["Reviews"])
app.include_router(reports_router, prefix="/api", tags=["Reports"])
app.include_router(agents_router, prefix="/api", tags=["Agents"])
app.include_router(webhooks_router, prefix="/api", tags=["Webhooks"])
app.include_router(policies_router, prefix="/api", tags=["Policies"])
app.include_router(audit_router, prefix="/api", tags=["Audit"])


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "CodeGuardian",
        "version": "0.1.0",
        "environment": settings.APP_ENV,
        "llm_provider": settings.LLM_PROVIDER,
    }
