from fastapi import FastAPI

from app.core.config import settings
from app.database.database import Base, engine

# Import all models here
from app.models.student_profile import StudentProfile
from app.api.student import router as student_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Parna Abhyas API",
    description="Student Growth Operating System (SGOS)",
    version="1.0.0",
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Parna Abhyas 🚀",
        "database": "Connected",
        "environment": settings.DATABASE_URL,
    }


app.include_router(student_router)