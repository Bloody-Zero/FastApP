from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from .user import UserResponse
from .task import TaskResponse


class CommentBase(BaseModel):
    content: str


class CommentCreate(CommentBase):
    task_id: int


class CommentUpdate(BaseModel):
    content: Optional[str] = None


class CommentResponse(CommentBase):
    id: int
    user_id: int
    task_id: int
    created_at: datetime
    updated_at: datetime
    user: UserResponse
    task: TaskResponse

    class Config:
        from_attributes = True