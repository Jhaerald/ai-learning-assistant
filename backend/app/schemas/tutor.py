from pydantic import BaseModel

class AskRequest(BaseModel):
    question: str
    document_id: int | None = None
    history: list[dict] | None = None