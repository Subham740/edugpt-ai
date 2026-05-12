# Local Models

Store model artifacts here for offline use.

Recommended layout:

```text
models/
  ollama/
  gguf/
  embeddings/
  speech/
    whisper/
    piper/
    vosk/
  vision/
    onnx/
    tensorrt/
    torchscript/
    tflite/
```

The default Docker stack mounts `models/ollama` into the Ollama container.
