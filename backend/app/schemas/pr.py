"""PullRequest schemas"""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class PullRequestBase(BaseModel):
    provider: str = "github"
    repo_owner: str
    repo_name: str
    pr_number: int
    title: str
    author: str
    source_branch: Optional[str] = None
    target_branch: Optional[str] = None
    status: str = "open"


class PullRequestCreate(PullRequestBase):
    pass


class PullRequestResponse(PullRequestBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
