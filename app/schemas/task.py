from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from .user import UserResponse


class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = 'pending'
    priority: str = 'medium'
    due_date: Optional[datetime] = None


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[datetime] = None


class TaskResponse(TaskBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    user: UserResponse

    class Config:
        from_attributes = True