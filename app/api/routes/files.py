from fastapi import APIRouter, Depends, HTTPException, UploadFile, File as FastAPIFile, Form
from sqlalchemy.orm import Session
from typing import List, Optional
import os

from app.core.database import get_db
from app.api.dependencies import get_current_active_user
from app.crud.file import get_files, get_file, create_file, update_file, delete_file
from app.schemas.file import FileResponse, FileUpdate
from app.models.user import User

router = APIRouter()


@router.get("/", response_model=List[FileResponse])
def read_files(
        task_id: Optional[int] = None,
        skip: int = 0,
        limit: int = 100,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    return get_files(
        db,
        user_id=current_user.id,
        task_id=task_id,
        skip=skip,
        limit=limit
    )


@router.get("/{file_id}", response_model=FileResponse)
def read_file(
        file_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    file = get_file(db, file_id=file_id)
    if file is None or file.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="File not found")
    return file


@router.post("/", response_model=FileResponse)
async def upload_file(
        file: UploadFile = FastAPIFile(...),
        task_id: Optional[int] = Form(None),
        description: Optional[str] = Form(None),
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")

    return await create_file(
        db=db,
        file=file,
        user_id=current_user.id,
        task_id=task_id,
        description=description
    )


@router.put("/{file_id}", response_model=FileResponse)
def update_existing_file(
        file_id: int,
        file_update: FileUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    file = get_file(db, file_id=file_id)
    if file is None or file.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="File not found")
    return update_file(db=db, file_id=file_id, file_update=file_update)


@router.delete("/{file_id}")
def delete_existing_file(
        file_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    file = get_file(db, file_id=file_id)
    if file is None or file.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="File not found")
    delete_file(db=db, file_id=file_id)
    return {"message": "File deleted successfully"}


@router.get("/{file_id}/download")
def download_file(
        file_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    file = get_file(db, file_id=file_id)
    if file is None or file.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="File not found")

    if not os.path.exists(file.file_path):
        raise HTTPException(status_code=404, detail="File not found on server")

    from fastapi.responses import FileResponse
    return FileResponse(
        path=file.file_path,
        filename=file.filename,
        media_type=file.mime_type
    )