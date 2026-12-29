from fastapi import APIRouter, HTTPException
from app.schemas.quiz import GenerateQuizRequest, SubmitQuizRequest
from app.services.rag import get_document_text
from app.services.quiz_generator import generate_quiz, mark_quiz
from app.services.progress import record_attempt

router = APIRouter(prefix="/quiz", tags=["Quiz"])

quiz_store: dict[int, dict] = {}
next_quiz_id = 1

@router.post("/generate")
def generate(request: GenerateQuizRequest):
    global next_quiz_id

    try:
        text = get_document_text(request.document_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    questions = generate_quiz(text, number_of_questions=request.number_of_questions)

    quiz_id = next_quiz_id
    next_quiz_id += 1
    quiz_store[quiz_id] = {"topic": request.topic, "questions": questions}

    safe_questions = [
        {"question": q["question"], "options": q["options"]}
        for q in questions
    ]

    return {"quiz_id": quiz_id, "topic": request.topic, "questions": safe_questions}

@router.post("/submit")
def submit(request: SubmitQuizRequest):
    if request.quiz_id not in quiz_store:
        raise HTTPException(status_code=404, detail="Quiz not found. Generate a quiz first.")

    stored = quiz_store[request.quiz_id]

    try:
        result = mark_quiz(stored["questions"], request.answers)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    record_attempt(
        user_id=request.user_id,
        topic=stored["topic"],
        score=result["score"],
        total=result["total"],
    )

    return result