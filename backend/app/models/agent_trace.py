"""AgentTrace model"""

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, func
from app.core.database import Base


class AgentTrace(Base):
    __tablename__ = "agent_traces"

    id = Column(Integer, primary_key=True, autoincrement=True)
    review_task_id = Column(Integer, ForeignKey("review_tasks.id"), nullable=False)
    agent_name = Column(String(100), nullable=False)
    status = Column(String(50), nullable=False, default="pending")  # pending / running / completed / failed
    input_summary = Column(Text, nullable=True)
    output_summary = Column(Text, nullable=True)
    tool_calls = Column(Text, nullable=True)  # JSON string
    latency_ms = Column(Integer, nullable=True)
    tokens_used = Column(Integer, nullable=True)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
