from fastapi import APIRouter
from app.services.progress import get_progress

router = APIRouter(prefix="/progress", tags=["Progress"])

@router.get("/{user_id}")
def progress(user_id: int):
    return get_progress(user_id)