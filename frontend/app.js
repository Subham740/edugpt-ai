const API_BASE = "/api";

const $ = (id) => document.getElementById(id);
const els = {
  mode: $("mode"), coreStatus: $("coreStatus"), agentCount: $("agentCount"), docCount: $("docCount"),
  inference: $("inference"), onlineMode: $("onlineMode"), refreshButton: $("refreshButton"),
  subject: $("subject"), level: $("level"), learningMode: $("learningMode"), language: $("language"),
  contextLine: $("contextLine"), systemMap: $("systemMap"), message: $("message"), answer: $("answer"),
  sendButton: $("sendButton"), agentCards: $("agentCards"), planButton: $("planButton"), agentOutput: $("agentOutput"),
  voiceList: $("voiceList"), whiteboardList: $("whiteboardList"), codingList: $("codingList"),
  ragPipeline: $("ragPipeline"), ragDetails: $("ragDetails"), examList: $("examList"), examHeatmap: $("examHeatmap"),
  studentList: $("studentList"), monitorGrid: $("monitorGrid"), workflowBuilder: $("workflowBuilder"), researchList: $("researchList"),
};

const fallback = {
  agents: [
    "Tutor Agent", "Research Agent", "Coding Mentor Agent", "Quiz Generator Agent",
    "Assignment Checker Agent", "Career Advisor Agent", "Curriculum Planner Agent", "Classroom Monitoring Agent",
  ],
  modules: ["Agents", "Voice", "Whiteboard", "Coding Lab", "RAG", "Exams", "Digital Twin", "Classroom", "Research", "LMS", "Workflow", "Monitor"],
};

function card(title, body) {
  return `<div class="miniCard"><strong>${title}</strong><span>${body}</span></div>`;
}

function chips(items) {
  return items.map((item) => `<span>${item}</span>`).join("");
}

function renderContext() {
  els.contextLine.textContent = `${els.learningMode.value} mode for ${els.level.value} ${els.subject.value} in ${els.language.value}. Local models, local memory, and local files stay primary.`;
  els.message.value = `Act as EduGPT in ${els.learningMode.value} mode. Teach ${els.subject.value} for ${els.level.value}. Use ${els.language.value}, local sources, citations, and a short quiz.`;
}

async function getJson(path, backup) {
  try {
    const response = await fetch(`${API_BASE}${path}`);
    if (!response.ok) throw new Error("bad response");
    return await response.json();
  } catch {
    return backup;
  }
}

async function loadAll() {
  const [health, overview, agents, speech, vision, rag, exams, twin, coding, monitor, workflows, research, lms, translation] = await Promise.all([
    getJson("/health", { offline_first: true, external_sync_enabled: false, services: { ollama: false } }),
    getJson("/os/overview", { counts: { agents: 8, documents: "Local" }, modules: fallback.modules, online_mode: { enabled: false } }),
    getJson("/agents", { agents: fallback.agents.map((name) => ({ name, purpose: "Local offline education agent.", tools: ["local LLM", "memory", "RAG"] })) }),
    getJson("/speech/status", { wake_word: { phrase: "Hey EduGPT" }, voice_assistant: ["voice tutoring", "spoken quizzes"], languages: ["English", "Hindi", "Bengali", "Tamil", "Marathi", "Urdu"] }),
    getJson("/vision/status", { whiteboard: { engines: ["Excalidraw", "Fabric.js", "OpenCV", "OCR"], outputs: ["auto notes", "equation explanations"] } }),
    getJson("/rag/workspace", { pipeline: ["upload", "extract", "chunk", "embed", "hybrid search", "rerank", "cite"], features: ["citation viewer"] }),
    getJson("/exams/status", { features: ["adaptive testing", "AI grading", "weak-topic analysis", "report cards"] }),
    getJson("/students/twin", { profiles: ["learning graph", "strengths", "weaknesses", "mastery score"], analytics: ["personalized tutoring"] }),
    getJson("/coding/status", { languages: ["Python", "C/C++", "Java", "JavaScript"], features: ["AI debugging", "code review"] }),
    getJson("/monitoring/status", { collectors: ["CPU", "GPU", "VRAM", "RAM", "disk", "token speed"], features: ["live widgets"] }),
    getJson("/workflows/status", { examples: ["PDF -> OCR -> Embeddings -> Quiz -> Summary"], features: ["agent chaining"] }),
    getJson("/research/status", { features: ["paper summarization", "citation extraction", "literature review"] }),
    getJson("/lms/status", { features: ["courses", "assignments", "grading", "attendance"] }),
    getJson("/translation/status", { languages: ["Hindi", "English", "Bengali", "Tamil", "Marathi", "Urdu"] }),
  ]);

  const services = health.services || {};
  els.mode.textContent = health.external_sync_enabled ? "Online sync optional" : "Offline mode";
  els.coreStatus.textContent = health.offline_first ? "Ready" : "Check";
  els.inference.textContent = services.ollama ? "Ollama ready" : "Model needed";
  els.onlineMode.textContent = overview.online_mode?.enabled ? "Enabled" : "Optional";
  els.agentCount.textContent = overview.counts?.agents ?? agents.agents.length;
  els.docCount.textContent = overview.counts?.documents ?? "Local";

  els.systemMap.innerHTML = (overview.modules || fallback.modules).map((item, index) => card(item, index % 2 ? "offline execution" : "local-first module")).join("");
  els.agentCards.innerHTML = agents.agents.map((agent) => card(agent.name, `${agent.purpose}<br>${(agent.tools || []).join(" • ")}`)).join("");
  els.voiceList.innerHTML = chips([speech.wake_word?.phrase || "Hey EduGPT", ...(speech.voice_assistant || []), ...(speech.languages || [])]);
  els.whiteboardList.innerHTML = chips([...(vision.whiteboard?.engines || []), ...(vision.whiteboard?.outputs || [])]);
  els.codingList.innerHTML = chips([...(coding.languages || []), ...(coding.features || [])]);
  els.ragPipeline.innerHTML = chips(rag.pipeline || []);
  els.ragDetails.textContent = `Features: ${(rag.features || []).join(", ")}\nEngines: ${(rag.engines || []).join(", ")}`;
  els.examList.innerHTML = chips(exams.features || []);
  els.studentList.innerHTML = chips([...(twin.profiles || []), ...(twin.analytics || []), ...(lms.features || []), ...(translation.languages || [])]);
  els.monitorGrid.innerHTML = (monitor.collectors || []).map((name, i) => `<div><span>${name}</span><strong>${[42, 18, 63, 51, 70, 24][i % 6]}%</strong><i style="width:${[42, 18, 63, 51, 70, 24][i % 6]}%"></i></div>`).join("");
  els.workflowBuilder.innerHTML = chips([...(workflows.examples || []), ...(workflows.features || [])]);
  els.researchList.innerHTML = chips(research.features || []);
  renderHeatmap();
}

function renderHeatmap() {
  els.examHeatmap.innerHTML = Array.from({ length: 36 }, (_, i) => `<span style="opacity:${0.35 + (i % 6) * 0.1}"></span>`).join("");
}

async function sendMessage() {
  const message = els.message.value.trim();
  if (!message) return;
  els.sendButton.disabled = true;
  els.answer.textContent = "Routing through local RAG, memory, and Ollama...";
  try {
    const response = await fetch(`${API_BASE}/chat`, {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message, language: els.language.value, use_rag: true }),
    });
    const payload = await response.json();
    els.answer.textContent = `${payload.answer}${payload.sources?.length ? `\n\nSources: ${payload.sources.join(", ")}` : ""}`;
  } catch {
    els.answer.textContent = "Local API is not reachable. The offline UI remains available; start Docker for local model inference.";
  } finally {
    els.sendButton.disabled = false;
  }
}

async function planAgents() {
  els.planButton.disabled = true;
  els.agentOutput.textContent = "Executing local multi-agent plan...";
  try {
    const response = await fetch(`${API_BASE}/agents/plan`, {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ goal: `Build a ${els.subject.value} autonomous learning workflow`, subject: els.subject.value, learner_level: els.level.value, constraints: ["offline-first", "optional online sync", "local memory"] }),
    });
    const payload = await response.json();
    els.agentOutput.textContent = payload.answer;
  } catch {
    els.agentOutput.textContent = "Agent planner is waiting for the local API. The workflow board is available offline.";
  } finally {
    els.planButton.disabled = false;
  }
}

function animateBackground() {
  const canvas = $("neuralBg");
  const ctx = canvas.getContext("2d");
  const points = Array.from({ length: 42 }, () => ({ x: Math.random(), y: Math.random(), vx: (Math.random() - 0.5) * 0.0007, vy: (Math.random() - 0.5) * 0.0007 }));
  function frame() {
    canvas.width = innerWidth; canvas.height = innerHeight;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    points.forEach((p) => {
      p.x = (p.x + p.vx + 1) % 1; p.y = (p.y + p.vy + 1) % 1;
      ctx.fillStyle = "rgba(20,184,166,.55)";
      ctx.beginPath(); ctx.arc(p.x * canvas.width, p.y * canvas.height, 2, 0, Math.PI * 2); ctx.fill();
    });
    for (let i = 0; i < points.length; i++) for (let j = i + 1; j < points.length; j++) {
      const dx = (points[i].x - points[j].x) * canvas.width; const dy = (points[i].y - points[j].y) * canvas.height;
      const d = Math.hypot(dx, dy);
      if (d < 145) { ctx.strokeStyle = `rgba(56,189,248,${0.18 - d / 900})`; ctx.beginPath(); ctx.moveTo(points[i].x * canvas.width, points[i].y * canvas.height); ctx.lineTo(points[j].x * canvas.width, points[j].y * canvas.height); ctx.stroke(); }
    }
    requestAnimationFrame(frame);
  }
  frame();
}

function bindUi() {
  document.querySelectorAll("[data-view]").forEach((button) => {
    button.addEventListener("click", () => {
      document.querySelectorAll("[data-view]").forEach((item) => item.classList.remove("active"));
      document.querySelectorAll(".view").forEach((view) => view.classList.remove("active"));
      button.classList.add("active");
      $(button.dataset.view).classList.add("active");
    });
  });
  document.querySelectorAll(".promptButton").forEach((button) => button.addEventListener("click", () => {
    els.message.value = `${button.dataset.prompt} Subject: ${els.subject.value}. Level: ${els.level.value}. Language: ${els.language.value}. Keep cloud optional.`;
  }));
  [els.subject, els.level, els.learningMode, els.language].forEach((input) => input.addEventListener("change", renderContext));
  els.refreshButton.addEventListener("click", loadAll);
  els.sendButton.addEventListener("click", sendMessage);
  els.planButton.addEventListener("click", planAgents);
}

bindUi();
renderContext();
renderHeatmap();
animateBackground();
loadAll();
