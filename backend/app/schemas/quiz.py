from pydantic import BaseModel

class GenerateQuizRequest(BaseModel):
    document_id: int
    topic: str
    number_of_questions: int = 5

class SubmitQuizRequest(BaseModel):
    quiz_id: int
    user_id: int
    answers: list[str]