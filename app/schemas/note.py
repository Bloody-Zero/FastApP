from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from .user import UserResponse


class NoteBase(BaseModel):
    title: str
    content: Optional[str] = None
    is_pinned: bool = False
    color: Optional[str] = None


class NoteCreate(NoteBase):
    pass


class NoteUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    is_pinned: Optional[bool] = None
    color: Optional[str] = None


class NoteResponse(NoteBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    user: UserResponse

    class Config:
        from_attributes = True