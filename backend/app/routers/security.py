from fastapi import APIRouter

from app.services.security import security_status

router = APIRouter(tags=["security"])


@router.get("/security/status")
async def status() -> dict:
    return security_status()
