from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.api.dependencies import get_current_active_user
from app.crud.comment import get_comments, get_comment, create_comment, update_comment, delete_comment
from app.schemas.comment import CommentResponse, CommentCreate, CommentUpdate
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=List[CommentResponse])
def read_comments(
    task_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return get_comments(
        db,
        user_id=current_user.id,
        task_id=task_id,
        skip=skip,
        limit=limit
    )

@router.get("/{comment_id}", response_model=CommentResponse)
def read_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    comment = get_comment(db, comment_id=comment_id)
    if comment is None or comment.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Comment not found")
    return comment

@router.post("/", response_model=CommentResponse)
def create_new_comment(
    comment: CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return create_comment(db=db, comment=comment, user_id=current_user.id)

@router.put("/{comment_id}", response_model=CommentResponse)
def update_existing_comment(
    comment_id: int,
    comment_update: CommentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    comment = get_comment(db, comment_id=comment_id)
    if comment is None or comment.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Comment not found")
    return update_comment(db=db, comment_id=comment_id, comment_update=comment_update)

@router.delete("/{comment_id}")
def delete_existing_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    comment = get_comment(db, comment_id=comment_id)
    if comment is None or comment.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Comment not found")
    delete_comment(db=db, comment_id=comment_id)
    return {"message": "Comment deleted successfully"}