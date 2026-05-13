from fastapi import APIRouter

from app.services.speech_ai import speech_status

router = APIRouter(tags=["speech"])


@router.get("/speech/status")
async def status() -> dict:
    return speech_status()
