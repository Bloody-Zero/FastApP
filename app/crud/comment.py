from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.comment import Comment
from app.schemas.comment import CommentCreate, CommentUpdate


def get_comment(db: Session, comment_id: int) -> Optional[Comment]:
    return db.query(Comment).filter(Comment.id == comment_id).first()


def get_comments(
        db: Session,
        user_id: int,
        task_id: Optional[int] = None,
        skip: int = 0,
        limit: int = 100
) -> List[Comment]:
    query = db.query(Comment).filter(Comment.user_id == user_id)

    if task_id:
        query = query.filter(Comment.task_id == task_id)

    return query.order_by(Comment.created_at.desc()).offset(skip).limit(limit).all()


def create_comment(db: Session, comment: CommentCreate, user_id: int) -> Comment:
    db_comment = Comment(**comment.dict(), user_id=user_id)
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment


def update_comment(db: Session, comment_id: int, comment_update: CommentUpdate) -> Optional[Comment]:
    db_comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if db_comment:
        update_data = comment_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_comment, field, value)
        db.commit()
        db.refresh(db_comment)
    return db_comment


def delete_comment(db: Session, comment_id: int) -> bool:
    db_comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if db_comment:
        db.delete(db_comment)
        db.commit()
        return True
    return False