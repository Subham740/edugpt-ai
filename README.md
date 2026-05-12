# AgriSense AI

AgriSense AI is an offline-first agricultural intelligence platform for localhost, private servers, intranets, labs, and edge devices. The default stack runs locally and keeps cloud access optional.

## Start Locally

```powershell
copy .env.example .env
docker-compose up --build
```

Open:

- Web console: http://localhost:3000
- Local API: http://localhost:8080/api/health
- Ollama: http://localhost:11434

For NVIDIA CUDA acceleration:

```powershell
docker-compose -f docker-compose.yml -f docker-compose.cuda.yml up --build
```

## Offline-First Guarantees

- No OpenAI API dependency.
- Local LLM serving through Ollama.
- SQLite fallback is available even when Postgres, MongoDB, or ChromaDB are not ready.
- ChromaDB telemetry is disabled.
- External sync is disabled by default with `ENABLE_EXTERNAL_SYNC=false`.
- Documents, maps, imagery, caches, and model files live under local folders.
- The chat endpoint degrades gracefully if Ollama is not running or a model has not been installed.

## Supported Local AI

LLMs:

- Llama 3
- Mistral
- Gemma
- Phi
- DeepSeek
- Quantized GGUF models through local runtimes

Speech:

- Whisper.cpp
- Piper TTS
- Vosk

Computer vision:

- ONNX Runtime
- TensorRT
- TorchScript
- TinyML and Edge TPU model slots

## Local Databases

The compose stack includes:

- PostgreSQL
- MongoDB
- ChromaDB
- SQLite fallback
- Local document storage
- Local cache directories

## Knowledge Base

Place offline agriculture materials in `data/knowledge_base` or upload UTF-8 text files through `POST /api/ingest`.

Recommended content:

- Crop manuals
- Soil guides
- Disease treatment guides
- Government schemes
- Research papers
- Local extension-office notes
- Farm SOPs

## Offline Bundle

Use `scripts/prepare-offline-bundle.ps1` on an internet-connected machine to collect Docker images, local data, and model files. Move `offline-bundle` to the air-gapped machine, load images, then run `docker-compose up --build`.

See `infrastructure/offline/OFFLINE_BUNDLE.md`.

## Internet Optional Mode

Keep the default for fully offline operation:

```env
ENABLE_EXTERNAL_SYNC=false
```

When internet exists, future sync workers can be enabled for:

- Weather
- Mandi prices
- Government updates
- Satellite imagery

Those workers should always read from and write to local cache first, so the platform continues working when connectivity disappears.
