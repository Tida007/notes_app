from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps

router = APIRouter()


@router.post("/", response_model=schemas.User)
def create_user(
    user_in: schemas.UserCreate,
    *, 
    db: Session = Depends(deps.get_db), 
) -> Any:
    """Create new user"""
    # check if user already exists
    user = crud.crud_user.get_user_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this username already exist in the system",
        )

    # 2 Use Crud to hash password and save
    return crud.crud_user.create_user(db, user=user_in)
