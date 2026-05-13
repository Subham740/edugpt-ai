# EduGPT Security

EduGPT defaults to privacy-first operation.

- Zero telemetry.
- No forced cloud synchronization.
- Local model serving.
- Local documents and indexes.
- Offline authentication and RBAC-ready policy structure.
- Audit logging under the local data volume.
- Read-only model mounts for the API.
- Container boundaries around services.

Production recommendations:

- Use encrypted local disks or encrypted Docker volumes.
- Restrict Ollama and database ports to trusted hosts.
- Put the UI and API behind local HTTPS.
- Review local consent policy before enabling attendance recognition or classroom monitoring.
- Keep optional sync workers disabled by default.
