"""Policy model"""

from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, func
from app.core.database import Base


class Policy(Base):
    __tablename__ = "policies"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    category = Column(String(100), nullable=False)  # security / quality / convention / test
    severity = Column(String(20), nullable=False, default="medium")
    rule_content = Column(Text, nullable=True)  # JSON or rule DSL
    enabled = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
