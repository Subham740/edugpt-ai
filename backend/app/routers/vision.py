from fastapi import APIRouter

from app.services.vision_ai import vision_status

router = APIRouter(tags=["vision"])


@router.get("/vision/status")
async def status() -> dict:
    return vision_status()
