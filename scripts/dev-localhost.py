from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FRONTEND = ROOT / "frontend"

AGENTS = [
    {"name": "Tutor Agent", "purpose": "Explains concepts and adapts lesson plans.", "tools": ["RAG", "local LLM", "student memory"]},
    {"name": "Research Agent", "purpose": "Reads local papers and builds evidence maps.", "tools": ["RAG", "citations", "research graph"]},
    {"name": "Coding Mentor Agent", "purpose": "Guides programming practice and reviews code offline.", "tools": ["Monaco", "Docker sandbox", "local LLM"]},
    {"name": "Quiz Generator Agent", "purpose": "Creates adaptive quizzes and explanations.", "tools": ["question bank", "rubrics"]},
    {"name": "Assignment Checker Agent", "purpose": "Grades assignments with local rubrics.", "tools": ["rubric engine", "audit logs"]},
    {"name": "Career Advisor Agent", "purpose": "Maps learning progress to pathways.", "tools": ["student twin", "curriculum graph"]},
    {"name": "Curriculum Planner Agent", "purpose": "Builds course plans and prerequisites.", "tools": ["knowledge graph", "planner"]},
    {"name": "Classroom Monitoring Agent", "purpose": "Summarizes local classroom signals.", "tools": ["OpenCV", "consent policy"]},
]


def build_no_data_answer(message):
    return (
        "EduGPT is running in offline demo mode without the full Docker API or Ollama model server.\n\n"
        "To generate model answers, start the Docker stack and load local models. To enrich RAG answers, add trusted local files first:\n"
        "- books, lecture notes, and assignments\n"
        "- research papers and lab manuals\n"
        "- curriculum documents and exam papers\n"
        "- DOCX, PPTX, PDF, Markdown, HTML, TXT, or CSV sources\n\n"
        f"Request received: {message}"
    )


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(FRONTEND), **kwargs)

    def _json(self, payload, status=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        if self.path == "/api/health":
            self._json(
                {
                    "status": "ok",
                    "mode": "offline",
                    "offline_first": True,
                    "local_ai_first": True,
                    "privacy_first": True,
                    "external_sync_enabled": False,
                    "services": {
                        "ollama": False,
                        "sqlite_fallback": True,
                        "local_documents": True,
                        "local_knowledge_base": True,
                        "speech_workspace": True,
                        "vision_workspace": True,
                        "offline_maps": True,
                    },
                }
            )
            return
        if self.path == "/api/agents":
            self._json({"offline": True, "agents": AGENTS})
            return
        if self.path == "/api/os/overview":
            self._json(
                {
                    "name": "EduGPT OS",
                    "offline_first": True,
                    "online_mode": {"enabled": False, "policy": "optional cache sync only"},
                    "counts": {"documents": 1, "students": 0, "memories": 0, "agent_logs": 0, "agents": len(AGENTS)},
                    "modules": [
                        "multi-agent control room", "offline voice assistant", "AI whiteboard", "coding lab",
                        "advanced RAG workspace", "examination system", "student digital twin", "live classroom dashboard",
                        "model manager", "system monitor", "research assistant", "notes generator", "knowledge graph",
                        "offline LMS", "workflow builder", "multilingual translation",
                    ],
                }
            )
            return
        if self.path == "/api/speech/status":
            self._json({"wake_word": {"phrase": "Hey EduGPT"}, "voice_assistant": ["voice commands", "voice tutoring", "lecture narration", "spoken quizzes"], "languages": ["English", "Hindi", "Bengali", "Tamil", "Marathi", "Urdu"]})
            return
        if self.path == "/api/vision/status":
            self._json({"whiteboard": {"engines": ["Excalidraw", "Fabric.js", "OpenCV", "OCR"], "outputs": ["concept maps", "auto notes", "equation explanations", "diagram explanations"]}})
            return
        if self.path == "/api/rag/workspace":
            self._json({"pipeline": ["upload", "extract", "chunk", "embed", "hybrid search", "rerank", "cite"], "features": ["indexing progress", "embedding manager", "chunk inspector", "citation viewer"], "engines": ["SQLite FTS", "ChromaDB", "FAISS", "BGE embeddings"]})
            return
        if self.path == "/api/exams/status":
            self._json({"features": ["quiz generation", "adaptive testing", "AI evaluation", "automated grading", "weak-topic analysis", "timed examinations", "offline proctoring", "report cards", "exam heatmaps"]})
            return
        if self.path == "/api/students/twin":
            self._json({"profiles": ["learning graph", "strengths", "weaknesses", "memory retention", "progress history", "roadmap", "mastery score"], "analytics": ["predictive analytics", "personalized tutoring", "adaptive curriculum"]})
            return
        if self.path == "/api/coding/status":
            self._json({"languages": ["Python", "C", "C++", "Java", "JavaScript"], "features": ["AI debugging", "syntax correction", "code explanation", "AI code review", "coding challenges", "local Git integration"]})
            return
        if self.path == "/api/monitoring/status":
            self._json({"collectors": ["CPU", "GPU", "VRAM", "RAM", "disk", "token speed", "latency", "throughput"], "features": ["animated graphs", "live widgets", "performance alerts"]})
            return
        if self.path == "/api/workflows/status":
            self._json({"examples": ["PDF -> OCR -> Embeddings -> Quiz -> Summary", "Lecture -> Transcript -> Notes -> Flashcards"], "features": ["visual pipelines", "agent chaining", "workflow execution", "workflow monitoring"]})
            return
        if self.path == "/api/research/status":
            self._json({"features": ["paper summarization", "citation extraction", "concept linking", "literature review generation", "research graph visualization", "hypothesis generation"]})
            return
        if self.path == "/api/lms/status":
            self._json({"features": ["course management", "assignments", "grading", "attendance", "announcements", "offline authentication", "AI grading"]})
            return
        if self.path == "/api/translation/status":
            self._json({"languages": ["Hindi", "English", "Bengali", "Tamil", "Marathi", "Urdu"], "features": ["offline translation", "multilingual tutoring", "multilingual voice assistant"]})
            return
        super().do_GET()

    def do_POST(self):
        if self.path == "/api/chat":
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length)
            try:
                message = json.loads(raw.decode("utf-8")).get("message", "")
            except json.JSONDecodeError:
                message = ""
            self._json(
                {
                    "answer": build_no_data_answer(message),
                    "model": "local-no-data-mode",
                    "offline": True,
                    "sources": [],
                    "degraded": True,
                }
            )
            return
        if self.path == "/api/agents/plan":
            self._json(
                {
                    "agent": "local_education_orchestrator",
                    "answer": build_no_data_answer("agent plan requested"),
                    "model": "local-no-data-mode",
                    "offline": True,
                    "sources": [],
                    "degraded": True,
                }
            )
            return
        self._json({"detail": "Not found"}, status=404)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 3000), Handler)
    print("EduGPT local demo running at http://127.0.0.1:3000")
    server.serve_forever()
