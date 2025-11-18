from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from .user import UserResponse


class FileBase(BaseModel):
    filename: str
    description: Optional[str] = None


class FileCreate(FileBase):
    task_id: Optional[int] = None


class FileUpdate(BaseModel):
    filename: Optional[str] = None
    description: Optional[str] = None


class FileResponse(FileBase):
    id: int
    user_id: int
    task_id: Optional[int]
    file_path: str
    file_size: int
    mime_type: str
    created_at: datetime
    updated_at: datetime
    user: UserResponse

    class Config:
        from_attributes = True