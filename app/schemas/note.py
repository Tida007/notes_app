from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

#Base properties
class NoteBase(BaseModel):
    title: str
    content: str
    tags: List[str] = [ ]

#Creation Propertise (user sends this)
class NoteCreate(NoteBase):
    pass

# Update Propertise (User sends this to edit)
class NoteUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    tags: Optional[List[str]] = None

# Return Propertise (API sends this back)
class Note(NoteBase):
    id: int
    owner_id: int
    update_at: Optional[datetime] = None

    class Config:
        from_attributes = True