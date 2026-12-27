from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Literal


PriorityType = Literal["Low", "Medium", "High"]
StatusType = Literal["Open", "In Progress", "Closed"]


class IssueCreate(BaseModel):
    user_id: int
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=5)
    priority: PriorityType = "Medium"
    status: StatusType = "Open"
    category_id: Optional[int] = None


class IssueUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=200)
    description: Optional[str] = Field(default=None, min_length=5)
    priority: Optional[PriorityType] = None
    status: Optional[StatusType] = None
    category_id: Optional[int] = None


class IssueResponse(BaseModel):
    issue_id: int
    user_id: int
    category_id: Optional[int]
    title: str
    description: str
    priority: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True