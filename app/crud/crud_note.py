from sqlalchemy.orm import Session
from app.models.note import Note
from app.schemas.note import NoteCreate, NoteUpdate

def get_note(db: Session, note_id: int):
    """Fetch a single note by its ID"""
    return db.query(Note).filter(Note.id == note_id).first()

def get_notes_by_user(db: Session, owner_id: int, skip: int = 0, limit: int = 100):
    """Fetch all notes belonging to a specific user with pagination"""
    return db.query(Note).filter(Note.owner_id == owner_id).offset(skip).limit(limit).all()

def create_note(db: Session, note: NoteCreate, owner_id: int):
    """Create a new note and link to the user"""
    db_note = Note(
        title=note.title,
        content=note.content,
        tags=note.tags, # SQLAlchemy handles the JSONB conversion
        owner_id=owner_id
    )
    db.add(db_note)
    db.commit()
    db.refresh(db_note)

    return db_note

def get(db: Session, id: int):
    """Retrieve a note by its ID"""
    return db.query(Note).filter(Note.id == id).first()

def get_user_notes(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    """Retrieve all notes for a specific user"""
    return db.query(Note).filter(Note.owner_id == user_id).offset(skip).limit(limit).all()

def update_note(db: Session, db_note: Note, note_in: NoteUpdate):
    """Update specific fields of an existing note"""
    update_data = note_in.model_dump(exclude_unset=True) # Only update fields provided
    
    for field in update_data:
        setattr(db_note, field, update_data[field])

    db.add(db_note)
    db.commit()
    db.refresh(db_note)

    return db_note
    
def delete_note(db: Session, note_id: int):
    """Delete a note from the database"""
    db_note = db.query(Note).filter(Note.id == note_id).first()
    if db_note:
        db.delete(db_note)
        db.commit()
    return db_note