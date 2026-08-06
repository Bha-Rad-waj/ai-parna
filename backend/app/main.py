from fastapi import FastAPI
from app.core.config import settings
# Create our application
app = FastAPI(
    title="AI-Parna",
    description="AI-powered multilingual employability platform",
    version="1.0.0"
)

# Home page
@app.get("/")
def home():
    return {
        "message": "Welcome to AI-Parna 🚀",
        "database_connected_to": settings.DATABASE_URL
    }