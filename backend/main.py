from fastapi import FastAPI
from app.api import tutor, documents, quiz, progress

app = FastAPI(title="AI-Powered Learning Assistant")

app.include_router(tutor.router)
app.include_router(documents.router)
app.include_router(quiz.router)
app.include_router(progress.router)

@app.get("/")
def health_check():
    return {"status": "ok", "message": "AI-Powered Learning Assistant API is running"}