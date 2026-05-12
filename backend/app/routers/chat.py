from fastapi import APIRouter

from app.schemas.chat import ChatRequest, ChatResponse
from app.services import rag

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    result = await rag.answer(request.message, request.language, request.model, request.use_rag)
    return ChatResponse(**result)
