"""ReviewTask model"""

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, func
from app.core.database import Base


class ReviewTask(Base):
    __tablename__ = "review_tasks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    pull_request_id = Column(Integer, ForeignKey("pull_requests.id"), nullable=False)
    status = Column(String(50), nullable=False, default="pending")  # pending / running / completed / failed
    quality_score = Column(Float, nullable=True)
    risk_level = Column(String(20), nullable=True)  # high / medium / low
    change_summary = Column(Text, nullable=True)
    started_at = Column(DateTime(timezone=True), nullable=True)
    finished_at = Column(DateTime(timezone=True), nullable=True)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
