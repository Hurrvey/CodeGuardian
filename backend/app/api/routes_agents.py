"""Agents API routes"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.core.database import get_db
from app.models.agent_trace import AgentTrace

router = APIRouter()


@router.get("/reviews/{review_id}/agents")
async def get_agent_traces(review_id: int, db: AsyncSession = Depends(get_db)):
    """Get agent execution traces for a review."""
    result = await db.execute(
        select(AgentTrace)
        .where(AgentTrace.review_task_id == review_id)
        .order_by(AgentTrace.created_at)
    )
    traces = result.scalars().all()

    if not traces:
        raise HTTPException(status_code=404, detail="No agent traces found for this review")

    total_latency = sum(t.latency_ms or 0 for t in traces)
    total_tokens = sum(t.tokens_used or 0 for t in traces)

    return {
        "review_id": review_id,
        "total_agents": len(traces),
        "total_latency_ms": total_latency,
        "total_tokens_used": total_tokens,
        "traces": [
            {
                "id": t.id,
                "agent_name": t.agent_name,
                "status": t.status,
                "latency_ms": t.latency_ms,
                "tokens_used": t.tokens_used,
                "output_summary": t.output_summary,
                "error_message": t.error_message,
                "created_at": t.created_at.isoformat() if t.created_at else None,
            }
            for t in traces
        ],
    }
