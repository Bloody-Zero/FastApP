import os
import shutil
from sqlalchemy.orm import Session
from typing import List, Optional
from fastapi import UploadFile, HTTPException
from app.models.file import File
from app.schemas.file import FileCreate, FileUpdate

UPLOAD_DIRECTORY = "uploads"


def ensure_upload_dir():
    os.makedirs(UPLOAD_DIRECTORY, exist_ok=True)


def get_file(db: Session, file_id: int) -> Optional[File]:
    return db.query(File).filter(File.id == file_id).first()


def get_files(
        db: Session,
        user_id: int,
        task_id: Optional[int] = None,
        skip: int = 0,
        limit: int = 100
) -> List[File]:
    query = db.query(File).filter(File.user_id == user_id)

    if task_id:
        query = query.filter(File.task_id == task_id)

    return query.offset(skip).limit(limit).all()


async def create_file(db: Session, file: UploadFile, user_id: int, task_id: Optional[int] = None,
                      description: Optional[str] = None) -> File:
    ensure_upload_dir()

    # Generate unique filename
    file_extension = os.path.splitext(file.filename)[1]
    unique_filename = f"{user_id}_{os.urandom(8).hex()}{file_extension}"
    file_path = os.path.join(UPLOAD_DIRECTORY, unique_filename)

    # Save file
    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)

    # Create file record
    db_file = File(
        filename=file.filename,
        file_path=file_path,
        file_size=len(content),
        mime_type=file.content_type,
        description=description,
        user_id=user_id,
        task_id=task_id
    )
    db.add(db_file)
    db.commit()
    db.refresh(db_file)
    return db_file


def update_file(db: Session, file_id: int, file_update: FileUpdate) -> Optional[File]:
    db_file = db.query(File).filter(File.id == file_id).first()
    if db_file:
        update_data = file_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_file, field, value)
        db.commit()
        db.refresh(db_file)
    return db_file


def delete_file(db: Session, file_id: int) -> bool:
    db_file = db.query(File).filter(File.id == file_id).first()
    if db_file:
        # Remove physical file
        if os.path.exists(db_file.file_path):
            os.remove(db_file.file_path)

        db.delete(db_file)
        db.commit()
        return True
    return False