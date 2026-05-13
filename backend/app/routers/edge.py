import platform

from fastapi import APIRouter

from app.core.settings import settings

router = APIRouter(tags=["edge"])


@router.get("/edge/status")
async def status() -> dict:
    return {
        "edge_ai_ready": True,
        "architecture": platform.machine(),
        "low_memory_mode": settings.low_memory_mode,
        "targets": ["Raspberry Pi", "NVIDIA Jetson Nano", "Jetson Xavier", "Intel NUC", "Edge TPU"],
        "optimizations": ["quantized inference", "CPU-only mode", "edge batching", "ARM-ready containers"],
    }
