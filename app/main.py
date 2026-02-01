from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.db.session import SessionLocal
from sqlalchemy import text
import os
from dotenv import load_dotenv

load_dotenv

app = FastAPI(
    title="Notes App API",
    description="A Production-ready FastAPI backend for note-taking",
    version="1.0.0"
)

@app.on_event("startup")
async def startup():
    db = SessionLocal()
    try:
        db.execute(text("SELECT 1"))
        print(f"Database connection successful")
        print(f"Database URL: {os.getenv('DATABASE_URL')}")
        db.close()
    except Exception as e:
        print(f"Database connection failed: {e}")

# 1 CORS Setup (Crucial for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Replace with specific domain on Production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Include all routes
app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "Welcome to the Notes App API. Go to /docs for Swagger UI."}