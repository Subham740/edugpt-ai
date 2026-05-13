# EduGPT Edge Deployment

Supported targets:

- Raspberry Pi
- NVIDIA Jetson Nano
- Jetson Xavier
- Intel NUC
- Edge TPU devices

Edge settings:

```env
LOW_MEMORY_MODE=true
DEFAULT_LLM=tinyllama:1.1b-chat
EMBEDDING_MODEL=nomic-embed-text
```

Recommendations:

- Prefer quantized 4-bit or 8-bit models.
- Use CPU-only mode on Raspberry Pi unless an accelerator is available.
- Use the CUDA compose overlay for Jetson devices with supported NVIDIA runtime.
- Keep batch sizes small.
- Preload only the models needed for the lesson or lab.
