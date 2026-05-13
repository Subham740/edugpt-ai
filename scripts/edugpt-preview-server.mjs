import http from "node:http";
import { readFile } from "node:fs/promises";
import path from "node:path";

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..").replace(/^\/([A-Za-z]:)/, "$1");
const frontend = path.join(root, "frontend");

const agents = [
  ["Tutor Agent", "Explains concepts and adapts lesson plans.", ["RAG", "local LLM", "student memory"]],
  ["Research Agent", "Reads local papers and builds evidence maps.", ["RAG", "citations", "research graph"]],
  ["Coding Mentor Agent", "Guides programming practice and reviews code offline.", ["Monaco", "Docker sandbox", "local LLM"]],
  ["Quiz Generator Agent", "Creates adaptive quizzes and explanations.", ["question bank", "rubrics"]],
  ["Assignment Checker Agent", "Grades assignments with local rubrics.", ["rubric engine", "audit logs"]],
  ["Career Advisor Agent", "Maps learning progress to pathways.", ["student twin", "curriculum graph"]],
  ["Curriculum Planner Agent", "Builds course plans and prerequisites.", ["knowledge graph", "planner"]],
  ["Classroom Monitoring Agent", "Summarizes local classroom signals.", ["OpenCV", "consent policy"]],
].map(([name, purpose, tools]) => ({ name, purpose, tools }));

const routes = {
  "/api/health": { status: "ok", mode: "offline", offline_first: true, local_ai_first: true, privacy_first: true, external_sync_enabled: false, services: { ollama: false, sqlite_fallback: true, local_documents: true, local_knowledge_base: true, speech_workspace: true, vision_workspace: true, offline_maps: true } },
  "/api/agents": { offline: true, agents },
  "/api/os/overview": { name: "EduGPT OS", offline_first: true, online_mode: { enabled: false, policy: "optional cache sync only" }, counts: { documents: 1, students: 0, memories: 0, agent_logs: 0, agents: agents.length }, modules: ["multi-agent control room", "offline voice assistant", "AI whiteboard", "coding lab", "advanced RAG workspace", "examination system", "student digital twin", "live classroom dashboard", "model manager", "system monitor", "research assistant", "notes generator", "knowledge graph", "offline LMS", "workflow builder", "multilingual translation"] },
  "/api/speech/status": { wake_word: { phrase: "Hey EduGPT" }, voice_assistant: ["voice commands", "voice tutoring", "lecture narration", "spoken quizzes"], languages: ["English", "Hindi", "Bengali", "Tamil", "Marathi", "Urdu"] },
  "/api/vision/status": { whiteboard: { engines: ["Excalidraw", "Fabric.js", "OpenCV", "OCR"], outputs: ["concept maps", "auto notes", "equation explanations", "diagram explanations"] } },
  "/api/rag/workspace": { pipeline: ["upload", "extract", "chunk", "embed", "hybrid search", "rerank", "cite"], features: ["indexing progress", "embedding manager", "chunk inspector", "citation viewer"], engines: ["SQLite FTS", "ChromaDB", "FAISS", "BGE embeddings"] },
  "/api/exams/status": { features: ["quiz generation", "adaptive testing", "AI evaluation", "automated grading", "weak-topic analysis", "timed examinations", "offline proctoring", "report cards", "exam heatmaps"] },
  "/api/students/twin": { profiles: ["learning graph", "strengths", "weaknesses", "memory retention", "progress history", "roadmap", "mastery score"], analytics: ["predictive analytics", "personalized tutoring", "adaptive curriculum"] },
  "/api/coding/status": { languages: ["Python", "C", "C++", "Java", "JavaScript"], features: ["AI debugging", "syntax correction", "code explanation", "AI code review", "coding challenges", "local Git integration"] },
  "/api/monitoring/status": { collectors: ["CPU", "GPU", "VRAM", "RAM", "disk", "token speed", "latency", "throughput"], features: ["animated graphs", "live widgets", "performance alerts"] },
  "/api/workflows/status": { examples: ["PDF -> OCR -> Embeddings -> Quiz -> Summary", "Lecture -> Transcript -> Notes -> Flashcards"], features: ["visual pipelines", "agent chaining", "workflow execution", "workflow monitoring"] },
  "/api/research/status": { features: ["paper summarization", "citation extraction", "concept linking", "literature review generation", "research graph visualization", "hypothesis generation"] },
  "/api/lms/status": { features: ["course management", "assignments", "grading", "attendance", "announcements", "offline authentication", "AI grading"] },
  "/api/translation/status": { languages: ["Hindi", "English", "Bengali", "Tamil", "Marathi", "Urdu"], features: ["offline translation", "multilingual tutoring", "multilingual voice assistant"] },
};

const mime = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8" };

function json(res, payload, status = 200) {
  res.writeHead(status, { "Content-Type": "application/json", "Cache-Control": "no-store" });
  res.end(JSON.stringify(payload));
}

export function startEdugptPreview(port = 3000) {
  const server = http.createServer(async (req, res) => {
    const url = new URL(req.url, `http://127.0.0.1:${port}`);
    if (routes[url.pathname]) return json(res, routes[url.pathname]);
    if (url.pathname === "/api/chat" || url.pathname === "/api/agents/plan") {
      req.resume();
      req.on("end", () => json(res, { agent: "local_education_orchestrator", answer: "EduGPT OS demo is running locally. Start Docker Compose and Ollama for full local inference, RAG citations, agent execution, and model benchmarks.", model: "local-demo-mode", offline: true, sources: ["edugpt-starter-guide.md"], degraded: true }));
      return;
    }
    const target = url.pathname === "/" ? "index.html" : url.pathname.replace(/^\//, "");
    const filePath = path.join(frontend, target);
    try {
      const body = await readFile(filePath);
      res.writeHead(200, { "Content-Type": mime[path.extname(filePath)] || "application/octet-stream", "Cache-Control": "no-store" });
      res.end(body);
    } catch {
      const body = await readFile(path.join(frontend, "index.html"));
      res.writeHead(200, { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" });
      res.end(body);
    }
  });
  return new Promise((resolve) => server.listen(port, "127.0.0.1", () => resolve(server)));
}
