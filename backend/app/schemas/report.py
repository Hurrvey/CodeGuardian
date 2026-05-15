"""Report schemas"""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class QualityReportResponse(BaseModel):
    id: int
    review_task_id: int
    summary: Optional[str] = None
    quality_score: Optional[float] = None
    risk_count_high: int = 0
    risk_count_medium: int = 0
    risk_count_low: int = 0
    must_fix_count: int = 0
    suggestion_count: int = 0
    manual_confirm_count: int = 0
    test_suggestion_count: int = 0
    quality_gate_status: Optional[str] = None
    defect_score: Optional[float] = None
    security_score: Optional[float] = None
    test_score: Optional[float] = None
    architecture_score: Optional[float] = None
    convention_score: Optional[float] = None
    created_at: datetime

    model_config = {"from_attributes": True}
