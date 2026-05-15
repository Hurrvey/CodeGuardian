"""AuditLog model"""

from sqlalchemy import Column, Integer, String, DateTime, Text, func
from app.core.database import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    actor = Column(String(255), nullable=False)
    action = Column(String(100), nullable=False)
    resource_type = Column(String(100), nullable=False)
    resource_id = Column(String(100), nullable=True)
    repo = Column(String(255), nullable=True)
    file_path = Column(String(500), nullable=True)
    metadata_json = Column(Text, nullable=True)  # JSON string for extra info
    created_at = Column(DateTime(timezone=True), server_default=func.now())
