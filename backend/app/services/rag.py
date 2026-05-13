from app.core.settings import settings
from app.services.local_store import LocalStore
from app.services.ollama import ollama


store = LocalStore(settings.sqlite_path)
store.seed_from_directory(settings.knowledge_dir)


def build_prompt(message: str, sources: list[dict[str, str]], language: str) -> str:
    context = "\n".join(f"- {item['filename']}: {item['excerpt']}" for item in sources)
    return f"""
You are EduGPT, a fully local AI education operating system.
Act as an expert tutor, classroom copilot, research assistant, and offline academic intelligence platform.
Use only local context and the user's prompt unless optional internet sync has explicitly supplied cached local data.
Give clear learning steps, cite local snippets by filename, and say what evidence is missing when the local corpus is insufficient.
Prefer the user's language when possible. Requested language: {language}.

Offline knowledge snippets:
{context or "No matching local snippets found."}

Learner/researcher/classroom question:
{message}
""".strip()


async def answer(message: str, language: str, model: str | None, use_rag: bool) -> dict:
    sources = store.search(message) if use_rag else []
    prompt = build_prompt(message, sources, language)
    if await ollama.is_available():
        generated = await ollama.generate(prompt, model)
        return {
            "answer": generated,
            "model": model or settings.default_llm,
            "offline": True,
            "sources": [source["filename"] for source in sources],
            "degraded": False,
        }

    fallback = (
        "EduGPT local AI is installed, but the Ollama service or selected model is not available yet. "
        "The platform remains offline-safe. Start Ollama and pull/load a supported local model such as "
        "Llama 3, Mistral, Gemma, Phi, DeepSeek, Qwen, TinyLlama, or a GGUF model to enable full local inference."
    )
    if sources:
        fallback += "\n\nLocal knowledge matches:\n" + "\n".join(
            f"- {source['filename']}: {source['excerpt']}" for source in sources
        )
    return {
        "answer": fallback,
        "model": model or settings.default_llm,
        "offline": True,
        "sources": [source["filename"] for source in sources],
        "degraded": True,
    }
