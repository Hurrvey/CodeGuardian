"""Webhooks API routes"""

from fastapi import APIRouter, Request, HTTPException
from app.core.logging import logger

router = APIRouter()


@router.post("/webhooks/github")
async def github_webhook(request: Request):
    """Receive GitHub PR webhooks."""
    # TODO: Implement in Phase 5 - GitHub/GitLab integration
    body = await request.json()
    event = request.headers.get("X-GitHub-Event", "unknown")
    logger.info(f"Received GitHub webhook: {event}")

    return {"status": "received", "event": event, "message": "GitHub webhook integration coming in Phase 5"}


@router.post("/webhooks/gitlab")
async def gitlab_webhook(request: Request):
    """Receive GitLab MR webhooks."""
    # TODO: Implement in Phase 5 - GitHub/GitLab integration
    body = await request.json()
    event = request.headers.get("X-Gitlab-Event", "unknown")
    logger.info(f"Received GitLab webhook: {event}")

    return {"status": "received", "event": event, "message": "GitLab webhook integration coming in Phase 5"}
