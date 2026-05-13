# EduGPT System Architecture

EduGPT is a modular local-first platform.

## Layers

1. Frontend console: localhost web UI, designed to evolve into Next.js, React, TailwindCSS, TypeScript, and Electron desktop packaging.
2. API gateway: FastAPI local core with REST endpoints and WebSocket-ready streaming extension points.
3. AI runtime: Ollama primary, with optional vLLM, llama.cpp, TensorRT-LLM, ONNX Runtime, and LocalAI.
4. RAG and document intelligence: local extraction, chunking-ready SQLite FTS, ChromaDB vector service, FAISS-ready module boundary, and citation generation.
5. Storage: PostgreSQL, MongoDB, SQLite fallback, ChromaDB, DuckDB-ready analytics, local filesystem object storage.
6. Agents: tutor, research, coding, lecture, and vision agent registry with local memory and offline planning prompts.
7. Speech and vision: offline engine slots for Whisper.cpp, Faster-Whisper, Vosk, Piper, Coqui, OpenCV, Tesseract, YOLOv8, ONNX, and MediaPipe.
8. Operations: Docker Compose, optional CUDA overlay, offline bundle scripts, audit logging, edge deployment notes.
9. EduGPT OS: dock UI, agent control room, voice assistant, AI whiteboard, coding lab, RAG workspace, exams, digital twins, LMS, monitoring, workflows.

## Offline Guarantees

- Core API, UI, document search, local storage, and agent planning do not require internet.
- Inference is local through Ollama or another local runtime.
- Optional internet sync must write to local cache and must not become a critical path.
- Telemetry is disabled by policy.

## Folder Structure

- `backend/app`: FastAPI core, routers, services, schemas.
- `frontend`: local web console served by NGINX.
- `data`: local documents, speech, vision, maps, caches.
- `models`: local model artifacts.
- `scripts`: offline install and model preparation helpers.
- `infrastructure`: offline, edge, security, and optional orchestration assets.
- `docs`: architecture, API, deployment, and usage guides.

## Next-Generation Modules

The `backend/app/services/education_os.py` layer describes production modules for exams, student digital twins, classroom dashboards, research, notes, workflows, coding, LMS, and multilingual tutoring. Each module is local-first and exposed through `backend/app/routers/os.py`.
