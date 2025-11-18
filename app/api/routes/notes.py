from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.api.dependencies import get_current_active_user
from app.crud.note import get_notes, get_note, create_note, update_note, delete_note
from app.schemas.note import NoteResponse, NoteCreate, NoteUpdate
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=List[NoteResponse])
def read_notes(
    skip: int = 0,
    limit: int = 100,
    is_pinned: Optional[bool] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return get_notes(
        db,
        user_id=current_user.id,
        skip=skip,
        limit=limit,
        is_pinned=is_pinned
    )

@router.get("/{note_id}", response_model=NoteResponse)
def read_note(
    note_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    note = get_note(db, note_id=note_id)
    if note is None or note.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Note not found")
    return note

@router.post("/", response_model=NoteResponse)
def create_new_note(
    note: NoteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return create_note(db=db, note=note, user_id=current_user.id)

@router.put("/{note_id}", response_model=NoteResponse)
def update_existing_note(
    note_id: int,
    note_update: NoteUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    note = get_note(db, note_id=note_id)
    if note is None or note.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Note not found")
    return update_note(db=db, note_id=note_id, note_update=note_update)

@router.delete("/{note_id}")
def delete_existing_note(
    note_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    note = get_note(db, note_id=note_id)
    if note is None or note.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Note not found")
    delete_note(db=db, note_id=note_id)
    return {"message": "Note deleted successfully"}