from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.note import Note
from app.schemas.note import NoteCreate, NoteUpdate


def get_note(db: Session, note_id: int) -> Optional[Note]:
    return db.query(Note).filter(Note.id == note_id).first()


def get_notes(
        db: Session,
        user_id: int,
        skip: int = 0,
        limit: int = 100,
        is_pinned: Optional[bool] = None
) -> List[Note]:
    query = db.query(Note).filter(Note.user_id == user_id)

    if is_pinned is not None:
        query = query.filter(Note.is_pinned == is_pinned)

    return query.order_by(Note.is_pinned.desc(), Note.updated_at.desc()).offset(skip).limit(limit).all()


def create_note(db: Session, note: NoteCreate, user_id: int) -> Note:
    db_note = Note(**note.dict(), user_id=user_id)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note


def update_note(db: Session, note_id: int, note_update: NoteUpdate) -> Optional[Note]:
    db_note = db.query(Note).filter(Note.id == note_id).first()
    if db_note:
        update_data = note_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_note, field, value)
        db.commit()
        db.refresh(db_note)
    return db_note


def delete_note(db: Session, note_id: int) -> bool:
    db_note = db.query(Note).filter(Note.id == note_id).first()
    if db_note:
        db.delete(db_note)
        db.commit()
        return True
    return False