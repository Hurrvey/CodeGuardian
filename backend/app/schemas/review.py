"""Review schemas"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class ReviewCommentResponse(BaseModel):
    id: int
    review_task_id: int
    file_path: str
    line_number: Optional[int] = None
    severity: str
    category: str
    confidence: float
    title: str
    body: Optional[str] = None
    suggestion: Optional[str] = None
    verification: Optional[str] = None
    evidence: Optional[str] = None
    classification: str
    rule_id: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class ReviewTaskResponse(BaseModel):
    id: int
    pull_request_id: int
    status: str
    quality_score: Optional[float] = None
    risk_level: Optional[str] = None
    change_summary: Optional[str] = None
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None
    error_message: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class ReviewDetailResponse(BaseModel):
    """Full review detail including PR info, comments, and quality report."""
    review: ReviewTaskResponse
    pr: Optional[dict] = None
    comments: List[ReviewCommentResponse] = []
    quality_report: Optional[dict] = None
    agent_traces: List[dict] = []
