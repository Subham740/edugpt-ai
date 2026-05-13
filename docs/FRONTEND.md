# EduGPT Frontend

The current checked-in console is a dependency-light local web UI served by NGINX so the Docker Compose stack can start in offline labs without requiring npm downloads.

Enterprise frontend target:

- Next.js
- React
- TailwindCSS
- TypeScript
- Electron desktop packaging

The UI already follows the target information architecture:

- Command cockpit
- Offline tutor
- Local multi-agent board
- Model manager
- Speech and vision status
- Security, storage, and deployment panels

When an offline Node modules cache is available, this folder can be upgraded to a full Next.js build while preserving the API contract documented in `docs/API.md`.
