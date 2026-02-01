from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import crud, schemas, models
from app.api import deps
from app.api.deps import get_current_user

router = APIRouter()


@router.post("/", response_model=schemas.Note)
def create_note(
    note_in: schemas.NoteCreate,
    *,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(get_current_user),
) -> Any:
    """Create a new note for the current user"""
    return crud.crud_note.create_note(db=db, note=note_in, owner_id=current_user.id)


@router.get("/", response_model=List[schemas.Note])
def get_user_notes(
    *,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(get_current_user),
) -> Any:
    """Get all notes for the current user"""
    return crud.crud_note.get_user_notes(db, user_id=current_user.id)


@router.get("/{note_id}", response_model=schemas.Note)
def get_note(
    note_id: int,
    *,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(get_current_user),
) -> Any:
    """Get a specific note by ID"""
    note = crud.crud_note.get(db, id=note_id)
    if not note or note.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Note not found"
        )
    return note


@router.put("/{note_id}", response_model=schemas.Note)
def update_note(
    note_id: int,
    note_in: schemas.NoteUpdate,
    *,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(get_current_user),
) -> Any:
    """Update a specific note"""
    note = crud.crud_note.get(db, id=note_id)
    if not note or note.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Note not found"
        )
    return crud.crud_note.update_note(db, db_note=note, note_in=note_in)


@router.patch("/{note_id}", response_model=schemas.Note)
def patch_note(
    *,
    db: Session = Depends(deps.get_db),
    note_id: int,
    note_in: schemas.NoteUpdate,
    current_user: models.user.User = Depends(deps.get_current_user),
) -> Any:
    """Partially update a note (only fiels provided in the request)."""
    # Fetch the existing note
    note = crud.crud_note.get_note(db, note_id=note_id)
    if not note or note.owner_id != current_user:
        raise HTTPException(status_code=403, detail="No permission")
    
    return crud.crud_note.update_note(db=db, db_note=note, note_in=note_in)


@router.delete("/{note_id}", status_code=204)
def delete_note(
    note_id: int,
    *,
    db: Session = Depends(deps.get_db),
    current_user: models.user.User = Depends(deps.get_current_user),
) -> None:
    """Delete a specific note"""
    note = crud.crud_note.get(db, id=note_id)
    if not note or note.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Note not found"
        )
    crud.crud_note.delete_note(db, note_id=note_id)

    return None
