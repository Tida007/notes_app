from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import get_password_hash
from sqlalchemy import func

# User Operations

def get_user_by_email(db: Session, email: str):
    # Find user by email
    return db.query(User).filter(User.email == email).first()

def get_user(db: Session, id: int):
    # Find user by ID
    return db.query(User).filter(User.id == id).first()

def create_user(db: Session, user: UserCreate) -> User:

    # Hash the password from UserCreate
    hashed_password = get_password_hash(user.password)

    db_user = User(
        email=user.email,
        hashed_password=hashed_password,
        is_active=True # Default new users to active
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user