from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from .user import UserResponse


class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None
    color: Optional[str] = None


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    color: Optional[str] = None


class CategoryResponse(CategoryBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    user: UserResponse
    tasks_count: Optional[int] = 0

    class Config:
        from_attributes = True