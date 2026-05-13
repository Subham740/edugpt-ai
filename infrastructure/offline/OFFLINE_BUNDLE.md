# Offline Installation Bundle

Prepare this bundle on an internet-connected machine, then move it to the offline school, lab, edge device, or private server.

Required bundle contents:

- Docker images saved as `.tar` files for `api`, `web`, `ollama/ollama`, `postgres`, `mongo`, and `chromadb/chroma`
- Ollama model directory under `models/ollama`
- GGUF model files under `models/gguf`
- ONNX/TensorRT/TorchScript vision models under `models/vision`
- Whisper.cpp, Piper, and Vosk model files under `models/speech`
- Local knowledge files under `data/knowledge_base`
- Offline map tiles under `data/maps/tiles`
- Local whiteboard, OCR, classroom, and research imagery under `data/vision`
- Python and npm dependency mirrors if rebuilding images inside an air-gapped environment

Offline startup:

```powershell
docker load -i offline-bundle/images/edugpt-images.tar
docker-compose up --build
```

Internet optional sync must remain disabled unless explicitly enabled with `ENABLE_EXTERNAL_SYNC=true`.
