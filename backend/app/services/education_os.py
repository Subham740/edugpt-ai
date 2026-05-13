from app.core.settings import settings
from app.services.local_agents import registry
from app.services.rag import store


def os_overview() -> dict:
    return {
        "name": "EduGPT OS",
        "offline_first": True,
        "online_mode": {
            "enabled": settings.enable_external_sync,
            "policy": "optional cache sync only; local functionality must not depend on cloud",
            "allowed_jobs": ["academic updates", "public datasets", "LMS import", "repository mirrors"],
        },
        "counts": {
            "documents": store.document_count(),
            "students": store.student_count(),
            "memories": store.memory_count(),
            "agent_logs": store.agent_log_count(),
            "agents": len(registry()),
        },
        "modules": [
            "multi-agent control room",
            "offline voice assistant",
            "AI whiteboard",
            "coding lab",
            "advanced RAG workspace",
            "examination system",
            "student digital twin",
            "live classroom dashboard",
            "model manager",
            "system monitor",
            "research assistant",
            "notes generator",
            "knowledge graph",
            "offline LMS",
            "workflow builder",
            "multilingual translation",
        ],
    }


def rag_workspace() -> dict:
    return {
        "document_count": store.document_count(),
        "supported_files": ["PDF", "DOCX", "PPTX", "TXT", "CSV", "Markdown", "HTML"],
        "pipeline": ["upload", "extract", "chunk", "embed", "hybrid search", "rerank", "cite"],
        "engines": ["SQLite FTS fallback", "ChromaDB", "FAISS", "sentence-transformers", "BGE embeddings"],
        "features": ["indexing progress", "embedding manager", "chunk inspector", "citation viewer", "private spaces"],
    }


def exam_system() -> dict:
    return {
        "offline": True,
        "features": [
            "quiz generation",
            "adaptive testing",
            "AI evaluation",
            "automated grading",
            "weak-topic analysis",
            "timed examinations",
            "offline proctoring",
            "report cards",
            "student ranking",
            "exam heatmaps",
        ],
    }


def classroom_dashboard() -> dict:
    return {
        "dashboards": ["teacher", "student", "admin"],
        "features": [
            "attendance tracking",
            "engagement monitoring",
            "assignment tracking",
            "performance visualization",
            "AI-generated recommendations",
            "local audit logs",
        ],
    }


def research_system() -> dict:
    return {
        "offline": True,
        "features": [
            "paper summarization",
            "citation extraction",
            "concept linking",
            "literature review generation",
            "research graph visualization",
            "hypothesis generation",
            "semantic paper explorer",
            "AI research notebook",
        ],
    }


def notes_engine() -> dict:
    return {
        "outputs": ["PDF", "DOCX", "Markdown"],
        "features": ["lecture summaries", "flashcards", "revision sheets", "mind maps", "concept trees", "key points"],
    }


def workflow_builder() -> dict:
    return {
        "examples": ["PDF -> OCR -> Embeddings -> Quiz -> Summary", "Lecture -> Transcript -> Notes -> Flashcards"],
        "features": ["visual pipelines", "agent chaining", "workflow execution", "workflow monitoring"],
        "inspiration": ["LangFlow", "Flowise", "n8n"],
    }


def monitoring_status() -> dict:
    return {
        "collectors": ["CPU", "GPU", "VRAM", "RAM", "disk", "token speed", "model latency", "throughput"],
        "features": ["animated graphs", "live widgets", "performance alerts"],
        "offline": True,
    }


def digital_twin() -> dict:
    return {
        "profiles": ["learning graph", "strengths", "weaknesses", "memory retention", "progress history", "roadmap", "mastery score"],
        "analytics": ["predictive analytics", "personalized tutoring", "adaptive curriculum"],
        "students": store.student_count(),
        "memories": store.memory_count(),
    }


def coding_lab() -> dict:
    return {
        "languages": ["Python", "C", "C++", "Java", "JavaScript"],
        "engines": ["Monaco Editor", "Judge0 local", "Docker sandboxing"],
        "features": ["AI debugging", "syntax correction", "code explanation", "AI code review", "coding challenges", "local Git integration"],
    }


def lms_status() -> dict:
    return {
        "roles": ["teacher", "student", "admin"],
        "features": ["courses", "assignments", "grading", "attendance", "announcements", "offline auth", "AI grading"],
    }


def translation_status() -> dict:
    return {
        "languages": ["Hindi", "English", "Bengali", "Tamil", "Marathi", "Urdu"],
        "features": ["offline translation", "multilingual tutoring", "multilingual voice assistant"],
    }
