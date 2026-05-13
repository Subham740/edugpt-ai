import platform

import httpx

from app.core.settings import settings


SUPPORTED_LOCAL_MODELS = [
    {"name": "llama3.1:8b-instruct-q4_K_M", "family": "Llama 3", "tier": "balanced"},
    {"name": "mistral:7b-instruct", "family": "Mistral", "tier": "balanced"},
    {"name": "gemma2:2b-instruct", "family": "Gemma", "tier": "edge"},
    {"name": "phi3:mini", "family": "Phi", "tier": "edge"},
    {"name": "qwen2.5:7b-instruct", "family": "Qwen", "tier": "balanced"},
    {"name": "deepseek-r1:7b", "family": "DeepSeek", "tier": "research"},
    {"name": "tinyllama:1.1b-chat", "family": "TinyLlama", "tier": "low-memory"},
    {"name": "nomic-embed-text", "family": "Nomic", "tier": "embedding"},
]


async def list_ollama_models() -> list[dict]:
    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            response = await client.get(f"{settings.ollama_url.rstrip('/')}/api/tags")
            response.raise_for_status()
            return list(response.json().get("models", []))
    except httpx.HTTPError:
        return []


async def runtime_status() -> dict:
    installed = await list_ollama_models()
    installed_names = {item.get("name") for item in installed}
    return {
        "primary_runtime": "ollama",
        "optional_runtimes": ["vLLM", "llama.cpp", "TensorRT-LLM", "ONNX Runtime", "LocalAI"],
        "default_model": settings.default_llm,
        "embedding_model": settings.embedding_model,
        "installed_models": installed,
        "catalog": [
            {**model, "installed": model["name"] in installed_names}
            for model in SUPPORTED_LOCAL_MODELS
        ],
        "scheduling": {
            "lazy_loading": True,
            "streaming": True,
            "memory_aware": True,
            "hot_swapping": True,
            "quantized_models": ["GGUF", "4-bit", "8-bit"],
            "low_memory_mode": settings.low_memory_mode,
            "cpu_gpu_modes": ["CPU", "CUDA", "ROCm", "Apple Silicon", "Jetson"],
            "host_architecture": platform.machine(),
        },
        "metrics": {
            "benchmarks_ready": True,
            "token_speed": "measured locally per model",
            "latency": "tracked locally",
            "throughput": "tracked locally",
            "gpu_ram_monitoring": "available through local collectors",
        },
    }
