"""Policy schemas"""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class PolicyBase(BaseModel):
    name: str
    description: Optional[str] = None
    category: str
    severity: str = "medium"
    rule_content: Optional[str] = None
    enabled: bool = True


class PolicyCreate(PolicyBase):
    pass


class PolicyUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    severity: Optional[str] = None
    rule_content: Optional[str] = None
    enabled: Optional[bool] = None


class PolicyResponse(PolicyBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
