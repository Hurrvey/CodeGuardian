"""QualityReport model"""

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, func
from app.core.database import Base


class QualityReport(Base):
    __tablename__ = "quality_reports"

    id = Column(Integer, primary_key=True, autoincrement=True)
    review_task_id = Column(Integer, ForeignKey("review_tasks.id"), nullable=False, unique=True)
    summary = Column(Text, nullable=True)
    quality_score = Column(Float, nullable=True)
    risk_count_high = Column(Integer, default=0)
    risk_count_medium = Column(Integer, default=0)
    risk_count_low = Column(Integer, default=0)
    must_fix_count = Column(Integer, default=0)
    suggestion_count = Column(Integer, default=0)
    manual_confirm_count = Column(Integer, default=0)
    test_suggestion_count = Column(Integer, default=0)
    quality_gate_status = Column(String(50), nullable=True)  # pass / conditional_pass / fail / manual_review_required
    defect_score = Column(Float, nullable=True)
    security_score = Column(Float, nullable=True)
    test_score = Column(Float, nullable=True)
    architecture_score = Column(Float, nullable=True)
    convention_score = Column(Float, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
