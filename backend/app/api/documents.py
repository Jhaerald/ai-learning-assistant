from fastapi import APIRouter, UploadFile, HTTPException
from app.services.document import extract_text_from_pdf, chunk_text
from app.services.rag import store_document, store_document_text, get_document_text
from app.services.summariser import summarise_text

router = APIRouter(prefix="/documents", tags=["Documents"])

router = APIRouter(prefix="/documents", tags=["Documents"])

next_document_id = 1

@router.post("/upload")
async def upload(file: UploadFile):
    global next_document_id

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")

    pdf_bytes = await file.read()

    try:
        text = extract_text_from_pdf(pdf_bytes)
    except Exception:
        raise HTTPException(status_code=400, detail="Could not read this PDF.")

    if not text.strip():
        raise HTTPException(status_code=400, detail="No text found in this PDF. It may be scanned.")

    chunks = chunk_text(text)
    document_id = next_document_id
    next_document_id += 1
    stored_count = store_document(document_id=document_id, chunks=chunks)
    store_document_text(document_id=document_id, text=text)

    return {
        "document_id": document_id,
        "filename": file.filename,
        "characters": len(text),
        "chunks_stored": stored_count,
    }

@router.post("/{document_id}/summarise")
def summarise(document_id: int):
    try:
        text = get_document_text(document_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    summary = summarise_text(text)
    return {"document_id": document_id, "summary": summary}