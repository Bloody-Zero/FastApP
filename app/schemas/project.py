from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from .user import UserResponse


class ProjectBase(BaseModel):
    name: str
    description: Optional[str] = None
    status: str = 'active'
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    is_public: bool = False


class ProjectCreate(ProjectBase):
    pass


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    is_public: Optional[bool] = None


class ProjectResponse(ProjectBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    user: UserResponse
    tasks_count: Optional[int] = 0

    class Config:
        from_attributes = True