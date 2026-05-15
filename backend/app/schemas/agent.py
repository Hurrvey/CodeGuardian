"""Agent schemas"""

from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import datetime


class AgentTraceResponse(BaseModel):
    id: int
    review_task_id: int
    agent_name: str
    status: str
    input_summary: Optional[str] = None
    output_summary: Optional[str] = None
    tool_calls: Optional[str] = None
    latency_ms: Optional[int] = None
    tokens_used: Optional[int] = None
    error_message: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class AgentResult(BaseModel):
    """Standard result from any agent execution."""
    agent_name: str
    status: str = "completed"
    output: dict = {}
    error: Optional[str] = None
    latency_ms: int = 0
    tokens_used: int = 0


class ReviewContext(BaseModel):
    """Context passed between agents during a review."""
    review_task_id: int
    pr_number: int
    repo_owner: str
    repo_name: str
    title: str
    author: str
    changed_files: List[str] = []
    diff_content: Optional[str] = None
    agent_results: dict[str, Any] = {}
