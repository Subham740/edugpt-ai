from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    language: str = "en"
    model: str | None = None
    use_rag: bool = True


class ChatResponse(BaseModel):
    answer: str
    model: str
    offline: bool
    sources: list[str] = []
    degraded: bool = False
