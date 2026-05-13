# EduGPT

EduGPT is an offline-first, local-AI-first education operating system for classrooms, research labs, private intranets, edge devices, and air-gapped environments. It is designed to keep critical AI tutoring, RAG, document intelligence, agents, speech, vision, and classroom workflows running locally after installation.

Cloud services are optional enhancements only. EduGPT does not require OpenAI, Claude, Gemini, or any external inference API.

## Start Locally

```powershell
copy .env.example .env
docker-compose up --build
```

Open:

- Web console: http://localhost:3000
- Local API: http://localhost:8080/api/health
- API docs: http://localhost:8080/docs
- Ollama: http://localhost:11434

For NVIDIA CUDA acceleration:

```powershell
docker-compose -f docker-compose.yml -f docker-compose.cuda.yml up --build
```

## What Runs Offline

- AI Tutor, Assignment Assistant, Research Assistant, Coding Mentor, Quiz Generator
- Offline RAG over local PDF, DOCX, PPTX, TXT, Markdown, HTML, and CSV files
- Local LLM inference through Ollama, with optional vLLM, llama.cpp, TensorRT-LLM, ONNX Runtime, and LocalAI slots
- SQLite fallback plus PostgreSQL, MongoDB, ChromaDB, FAISS-ready vector architecture, and DuckDB analytics guidance
- Offline speech pipeline slots for Whisper.cpp, Faster-Whisper, Vosk, Piper TTS, and Coqui TTS
- Offline vision pipeline slots for OpenCV, Tesseract OCR, YOLOv8, ONNX Runtime, and MediaPipe
- Local agents for tutoring, research, coding, lectures, and vision workflows
- Zero telemetry defaults, offline authentication/RBAC-ready structure, local audit logging, and air-gap deployment docs

## Core API

- `GET /api/health` checks offline services and capability flags.
- `POST /api/chat` asks the local EduGPT tutor with optional RAG.
- `POST /api/ingest` indexes local documents.
- `GET /api/models` lists local model runtime state and supported model catalog.
- `GET /api/agents` lists local autonomous education agents.
- `POST /api/agents/plan` creates a local-only workflow plan.
- `GET /api/speech/status`, `/api/vision/status`, `/api/edge/status`, `/api/security/status` expose offline subsystem readiness.
- `GET /api/os/overview` and the EduGPT OS endpoints expose agents, exams, digital twins, classroom dashboards, workflows, research, LMS, coding, monitoring, and multilingual readiness.

## Local Models

Primary runtime: Ollama.

Recommended starter models:

- `llama3.1:8b-instruct-q4_K_M`
- `mistral:7b-instruct`
- `gemma2:2b-instruct`
- `phi3:mini`
- `qwen2.5:7b-instruct`
- `deepseek-r1:7b`
- `tinyllama:1.1b-chat`
- `nomic-embed-text`

Install models on a connected machine, then copy `models/ollama` into the offline bundle:

```powershell
.\scripts\install-local-models.ps1
```

## Offline Bundle

Use this on an internet-connected staging machine:

```powershell
.\scripts\prepare-offline-bundle.ps1
```

Move the generated `offline-bundle` folder to the air-gapped machine, load the Docker images, copy model files, and run:

```powershell
docker-compose up --build
```

See [Offline Usage Guide](docs/OFFLINE_USAGE.md) and [Deployment Guide](docs/DEPLOYMENT.md).

## Architecture

See [System Architecture](docs/ARCHITECTURE.md), [Next-Generation Upgrade](docs/NEXT_GEN_UPGRADE.md), [API Documentation](docs/API.md), [Database Schema](docs/DATABASE_SCHEMA.md), [Security](docs/SECURITY.md), and [Edge Deployment](docs/EDGE_DEPLOYMENT.md).
