"""ReviewComment model"""

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, func
from app.core.database import Base


class ReviewComment(Base):
    __tablename__ = "review_comments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    review_task_id = Column(Integer, ForeignKey("review_tasks.id"), nullable=False)
    file_path = Column(String(500), nullable=False)
    line_number = Column(Integer, nullable=True)
    severity = Column(String(20), nullable=False)  # high / medium / low
    category = Column(String(100), nullable=False)  # authorization, transaction_consistency, pii_leak, etc.
    confidence = Column(Float, nullable=False)
    title = Column(String(500), nullable=False)
    body = Column(Text, nullable=True)
    suggestion = Column(Text, nullable=True)
    verification = Column(Text, nullable=True)
    evidence = Column(Text, nullable=True)
    classification = Column(String(50), nullable=False, default="must_fix")  # must_fix / suggestion / manual_confirm
    rule_id = Column(String(50), nullable=True)
    git_comment_id = Column(String(100), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
