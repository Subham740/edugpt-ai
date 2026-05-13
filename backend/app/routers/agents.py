from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.local_agents import registry
from app.services.rag import answer

router = APIRouter(tags=["agents"])


class AgentTask(BaseModel):
    goal: str
    subject: str | None = None
    learner_level: str | None = None
    location: str | None = None
    constraints: list[str] = Field(default_factory=list)


@router.get("/agents")
async def agents() -> dict:
    return {"offline": True, "agents": registry()}


@router.post("/agents/plan")
async def plan(task: AgentTask) -> dict:
    prompt = (
        "Create a local-only autonomous education workflow. Include tutoring steps, needed local files, "
        "offline tools to use, risks, privacy notes, assessment checks, and next actions.\n"
        f"Goal: {task.goal}\nSubject: {task.subject or 'unknown'}\nLearner level: {task.learner_level or 'unknown'}\n"
        f"Location/classroom: {task.location or 'unknown'}\n"
        f"Constraints: {', '.join(task.constraints) or 'none'}"
    )
    result = await answer(prompt, "en", None, True)
    return {"agent": "local_education_orchestrator", **result}
