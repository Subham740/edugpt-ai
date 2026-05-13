# EduGPT Local Models

Place local model artifacts here. This directory is mounted read-only by the API and mounted as Ollama storage by the `ollama` service.

Recommended layout:

- `models/ollama` for Ollama model blobs and manifests
- `models/gguf` for llama.cpp GGUF models
- `models/onnx` for ONNX speech and vision models
- `models/tensorrt` for TensorRT engines
- `models/edgetpu` for Edge TPU compiled models

Cloud model APIs are not required. Copy this folder into an offline bundle to move EduGPT into an air-gapped environment.
