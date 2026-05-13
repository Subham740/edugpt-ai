from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_mode: str = Field("offline", alias="EDUGPT_MODE")
    data_dir: Path = Field(Path("/data"), alias="EDUGPT_DATA_DIR")
    sqlite_path: Path = Field(Path("/data/edugpt.sqlite3"), alias="SQLITE_PATH")
    ollama_url: str = Field("http://ollama:11434", alias="OLLAMA_URL")
    default_llm: str = Field("llama3.1:8b-instruct-q4_K_M", alias="DEFAULT_LLM")
    embedding_model: str = Field("nomic-embed-text", alias="EMBEDDING_MODEL")
    chroma_url: str = Field("http://chromadb:8000", alias="CHROMA_URL")
    enable_external_sync: bool = Field(False, alias="ENABLE_EXTERNAL_SYNC")
    low_memory_mode: bool = Field(False, alias="LOW_MEMORY_MODE")
    encryption_enabled: bool = Field(True, alias="LOCAL_ENCRYPTION_ENABLED")
    audit_log_path: Path = Field(Path("/data/audit/edugpt-audit.log"), alias="AUDIT_LOG_PATH")
    cors_origins: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]

    @property
    def knowledge_dir(self) -> Path:
        return self.data_dir / "knowledge_base"

    @property
    def documents_dir(self) -> Path:
        return self.data_dir / "documents"

    @property
    def speech_dir(self) -> Path:
        return self.data_dir / "speech"

    @property
    def vision_dir(self) -> Path:
        return self.data_dir / "vision"

    @property
    def maps_dir(self) -> Path:
        return self.data_dir / "maps"


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    settings.data_dir.mkdir(parents=True, exist_ok=True)
    settings.knowledge_dir.mkdir(parents=True, exist_ok=True)
    settings.documents_dir.mkdir(parents=True, exist_ok=True)
    settings.speech_dir.mkdir(parents=True, exist_ok=True)
    settings.vision_dir.mkdir(parents=True, exist_ok=True)
    settings.maps_dir.mkdir(parents=True, exist_ok=True)
    settings.audit_log_path.parent.mkdir(parents=True, exist_ok=True)
    return settings


settings = get_settings()
