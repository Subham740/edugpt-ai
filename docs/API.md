# EduGPT API Documentation

Base URL: `http://localhost:8080/api`

## Health

`GET /health`

Returns offline mode, local service readiness, privacy flags, and capability list.

## Chat

`POST /chat`

```json
{
  "message": "Explain photosynthesis for high school and cite local notes.",
  "language": "en",
  "model": "llama3.1:8b-instruct-q4_K_M",
  "use_rag": true
}
```

Returns an answer, model name, source filenames, and degradation status if Ollama is unavailable.

## Ingest

`POST /ingest`

Multipart file upload. Supported local document types: PDF, DOCX, PPTX, TXT, Markdown, HTML, CSV.

## Models

`GET /models`

Returns primary runtime, optional runtime slots, installed Ollama models, supported catalog, and scheduling flags.

## Agents

`GET /agents`

Returns local agent registry.

`POST /agents/plan`

```json
{
  "goal": "Prepare a calculus revision workflow",
  "subject": "Mathematics",
  "learner_level": "Undergraduate",
  "constraints": ["offline-first", "local models only"]
}
```

## Offline Subsystems

- `GET /speech/status`
- `GET /vision/status`
- `GET /edge/status`
- `GET /security/status`

## EduGPT OS

- `GET /os/overview`
- `GET /rag/workspace`
- `GET /exams/status`
- `GET /classroom/status`
- `GET /research/status`
- `GET /notes/status`
- `GET /workflows/status`
- `GET /monitoring/status`
- `GET /students/twin`
- `GET /coding/status`
- `GET /lms/status`
- `GET /translation/status`
