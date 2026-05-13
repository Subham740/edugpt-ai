from fastapi import APIRouter

from app.services.model_manager import runtime_status

router = APIRouter(tags=["models"])


@router.get("/models")
async def models() -> dict:
    return await runtime_status()
