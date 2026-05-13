from fastapi import APIRouter

from app.services.education_os import (
    classroom_dashboard,
    coding_lab,
    digital_twin,
    exam_system,
    lms_status,
    monitoring_status,
    notes_engine,
    os_overview,
    rag_workspace,
    research_system,
    translation_status,
    workflow_builder,
)

router = APIRouter(tags=["edugpt-os"])


@router.get("/os/overview")
async def overview() -> dict:
    return os_overview()


@router.get("/rag/workspace")
async def rag() -> dict:
    return rag_workspace()


@router.get("/exams/status")
async def exams() -> dict:
    return exam_system()


@router.get("/classroom/status")
async def classroom() -> dict:
    return classroom_dashboard()


@router.get("/research/status")
async def research() -> dict:
    return research_system()


@router.get("/notes/status")
async def notes() -> dict:
    return notes_engine()


@router.get("/workflows/status")
async def workflows() -> dict:
    return workflow_builder()


@router.get("/monitoring/status")
async def monitoring() -> dict:
    return monitoring_status()


@router.get("/students/twin")
async def students() -> dict:
    return digital_twin()


@router.get("/coding/status")
async def coding() -> dict:
    return coding_lab()


@router.get("/lms/status")
async def lms() -> dict:
    return lms_status()


@router.get("/translation/status")
async def translation() -> dict:
    return translation_status()
