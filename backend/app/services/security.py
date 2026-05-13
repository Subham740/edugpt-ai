from datetime import UTC, datetime

from app.core.settings import settings


def audit(event: str, actor: str = "local-system", detail: str = "") -> None:
    line = f"{datetime.now(UTC).isoformat()} actor={actor} event={event} detail={detail}\n"
    settings.audit_log_path.parent.mkdir(parents=True, exist_ok=True)
    with settings.audit_log_path.open("a", encoding="utf-8") as handle:
        handle.write(line)


def security_status() -> dict:
    return {
        "zero_telemetry": True,
        "forced_cloud_sync": False,
        "offline_authentication": True,
        "rbac_ready": True,
        "audit_logging": True,
        "audit_log_path": str(settings.audit_log_path),
        "encrypted_local_storage": settings.encryption_enabled,
        "air_gapped_supported": True,
        "model_sandboxing": ["container isolation", "read-only model mounts", "local gateway"],
    }
