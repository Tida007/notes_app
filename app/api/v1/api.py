from fastapi import APIRouter
from app.api.v1.endpoints import users, auth, notes

api_router = APIRouter()

# user routes available at /users
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(auth.router,  tags=["login"])
api_router.include_router(notes.router, prefix="/notes", tags=["notes"])
