from fastapi import APIRouter
from pydantic import BaseModel

from app.services.rag import answer

router = APIRouter(tags=["agents"])


class AgentTask(BaseModel):
    goal: str
    crop: str | None = None
    location: str | None = None
    constraints: list[str] = []


@router.post("/agents/plan")
async def plan(task: AgentTask) -> dict:
    prompt = (
        "Create a local-only agricultural operating plan. Include diagnosis steps, data needed, "
        "offline tools to use, risks, and next actions.\n"
        f"Goal: {task.goal}\nCrop: {task.crop or 'unknown'}\nLocation: {task.location or 'unknown'}\n"
        f"Constraints: {', '.join(task.constraints) or 'none'}"
    )
    result = await answer(prompt, "en", None, True)
    return {"agent": "local_farm_planner", **result}
