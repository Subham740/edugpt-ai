# EduGPT Folder Structure

```text
EduGPT/
  backend/
    app/
      core/          settings and local-first configuration
      routers/       REST API modules
      schemas/       request and response models
      services/      RAG, Ollama, models, agents, speech, vision, security
  frontend/          offline web console served by NGINX
  data/
    knowledge_base/  seed academic corpus
    documents/       uploaded educational files
    speech/          local audio and transcripts
    vision/          OCR, whiteboard, image artifacts
    maps/            offline tiles and local visualization data
  models/
    ollama/          local Ollama model storage
    gguf/            llama.cpp models
    onnx/            speech and vision models
    tensorrt/        optimized NVIDIA engines
    edgetpu/         compiled Edge TPU models
  infrastructure/
    edge/            Raspberry Pi, Jetson, and NUC profiles
    kubernetes/      optional private-cluster manifests
    offline/         air-gap bundle guide
    security/        certificates, RBAC, audit retention
  scripts/           startup, model install, offline bundle helpers
  docs/              architecture, API, deployment, security, research
```
