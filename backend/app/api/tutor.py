from fastapi import APIRouter, HTTPException
from app.schemas.tutor import AskRequest
from app.services.ai_tutor import ask_tutor
from app.services.rag import retrieve

router = APIRouter(prefix="/tutor", tags=["Tutor"])

@router.post("/ask")
def ask(request: AskRequest):
    context = None

    if request.document_id is not None:
        try:
            chunks = retrieve(document_id=request.document_id, question=request.question)
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))
        context = "\n\n".join(chunks)

    answer = ask_tutor(
        question=request.question,
        history=request.history,
        context=context,
    )
    return {"answer": answer}