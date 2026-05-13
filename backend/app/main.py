from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.settings import settings
from app.routers import agents, chat, edge, health, ingest, models, os, security, speech, vision


app = FastAPI(
    title="EduGPT Local Core",
    description="Offline-first AI education operating system API. Cloud integrations are optional only.",
    version="0.2.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api")
app.include_router(chat.router, prefix="/api")
app.include_router(ingest.router, prefix="/api")
app.include_router(agents.router, prefix="/api")
app.include_router(models.router, prefix="/api")
app.include_router(speech.router, prefix="/api")
app.include_router(vision.router, prefix="/api")
app.include_router(edge.router, prefix="/api")
app.include_router(security.router, prefix="/api")
app.include_router(os.router, prefix="/api")
