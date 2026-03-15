from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import upload, quiz
import os

app = FastAPI(
    title="AI Quiz Generator API",
    description="Generate quizzes from video using Whisper + Gemini",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("uploads", exist_ok=True)

app.include_router(upload.router, prefix="/api/v1", tags=["Upload"])
app.include_router(quiz.router, prefix="/api/v1", tags=["Quiz"])

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "Quiz Generator API is running",
        "services": {
            "transcription": "Whisper (local)",
            "quiz_generation": "Gemini API"
        }
    }