from fastapi import APIRouter

from app.core.settings import settings
from app.services.ollama import ollama

router = APIRouter(tags=["health"])


@router.get("/health")
async def health() -> dict:
    ollama_ready = await ollama.is_available()
    return {
        "status": "ok",
        "mode": settings.app_mode,
        "offline_first": True,
        "external_sync_enabled": settings.enable_external_sync,
        "services": {
            "ollama": ollama_ready,
            "sqlite_fallback": settings.sqlite_path.exists(),
            "local_documents": settings.documents_dir.exists(),
            "local_knowledge_base": settings.knowledge_dir.exists(),
        },
        "capabilities": [
            "local_llm",
            "offline_rag",
            "local_documents",
            "sqlite_fallback",
            "optional_postgres",
            "optional_mongodb",
            "optional_chromadb",
            "offline_maps",
            "offline_speech",
            "offline_vision",
            "edge_deployment",
        ],
    }
