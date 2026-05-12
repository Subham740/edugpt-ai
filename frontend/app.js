const API_BASE = "/api";

const els = {
  mode: document.getElementById("mode"),
  coreStatus: document.getElementById("coreStatus"),
  serviceCount: document.getElementById("serviceCount"),
  inference: document.getElementById("inference"),
  message: document.getElementById("message"),
  answer: document.getElementById("answer"),
  sendButton: document.getElementById("sendButton"),
  refreshButton: document.getElementById("refreshButton"),
  ollamaCapability: document.getElementById("ollamaCapability"),
  district: document.getElementById("district"),
  crop: document.getElementById("crop"),
  season: document.getElementById("season"),
  weatherCard: document.getElementById("weatherCard"),
  soilCard: document.getElementById("soilCard"),
  mandiCard: document.getElementById("mandiCard"),
  schemeCard: document.getElementById("schemeCard"),
  contextLine: document.getElementById("contextLine"),
  diseaseRisk: document.getElementById("diseaseRisk"),
  waterRisk: document.getElementById("waterRisk"),
  marketRisk: document.getElementById("marketRisk"),
  diseaseBar: document.getElementById("diseaseBar"),
  waterBar: document.getElementById("waterBar"),
  marketBar: document.getElementById("marketBar"),
  calendar: document.getElementById("calendar"),
  agentPlan: document.getElementById("agentPlan"),
};

function setEmptyBar(bar) {
  bar.style.width = "0%";
  bar.dataset.level = "empty";
}

function renderMissingDataState() {
  const district = els.district.value;
  const crop = els.crop.value;
  const season = els.season.value;

  els.contextLine.textContent = `${crop} in ${district}, Uttar Pradesh during ${season}. Verified local datasets are not loaded yet.`;
  els.weatherCard.textContent = "Weather: no verified local weather cache loaded.";
  els.soilCard.textContent = "Soil: no district soil-health dataset loaded.";
  els.mandiCard.textContent = "Mandi: no verified mandi price cache loaded.";
  els.schemeCard.textContent = "Schemes: no local government scheme documents loaded.";

  els.diseaseRisk.textContent = "No data";
  els.waterRisk.textContent = "No data";
  els.marketRisk.textContent = "No data";
  setEmptyBar(els.diseaseBar);
  setEmptyBar(els.waterBar);
  setEmptyBar(els.marketBar);

  els.calendar.innerHTML = [
    "No verified crop calendar loaded.",
    "Add district crop calendars to local storage.",
    "Connect real weather, soil, mandi, and scheme datasets.",
  ]
    .map((stage, index) => `<div class="timelineItem empty"><strong>${index + 1}</strong><span>${stage}</span></div>`)
    .join("");

  const tasks = [
    "Load verified district weather cache.",
    "Load soil-health card or lab report data.",
    "Load official crop calendar and treatment guides.",
    "Load mandi price cache from a trusted source.",
    "Then generate local AI advisories from those files.",
  ];
  els.agentPlan.innerHTML = tasks.map((task) => `<li>${task}</li>`).join("");

  els.message.value = `Use only verified local data for ${crop} in ${district}, Uttar Pradesh during ${season}. If no dataset is loaded, say what data is missing.`;
}

async function loadHealth() {
  try {
    const response = await fetch(`${API_BASE}/health`);
    const health = await response.json();
    const services = health.services || {};
    const count = Object.values(services).filter(Boolean).length;
    els.mode.textContent = health.external_sync_enabled ? "Internet optional sync enabled" : "Offline mode";
    els.coreStatus.textContent =
      services.local_documents || services.local_knowledge_base ? "Data loaded" : "No data loaded";
    els.serviceCount.textContent = `${count}/4`;
    els.inference.textContent = services.ollama ? "Ollama ready" : "Model needed";
    els.ollamaCapability.classList.toggle("muted", !services.ollama);
  } catch {
    els.mode.textContent = "Local API unavailable";
    els.coreStatus.textContent = "Server offline";
    els.inference.textContent = "Start stack";
  }
}

async function sendMessage() {
  const message = els.message.value.trim();
  if (!message) return;
  const district = els.district.value;
  const crop = els.crop.value;
  const season = els.season.value;
  els.sendButton.disabled = true;
  els.answer.textContent = "Checking local datasets...";
  try {
    const response = await fetch(`${API_BASE}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        message: `[Location: ${district}, Uttar Pradesh] [Crop: ${crop}] [Season: ${season}] ${message}`,
        language: "en",
        use_rag: true,
      }),
    });
    const payload = await response.json();
    els.answer.textContent = payload.answer;
  } catch {
    els.answer.textContent = "Local API is not reachable. Start the local server or Docker stack first.";
  } finally {
    els.sendButton.disabled = false;
  }
}

document.querySelectorAll(".tab").forEach((tab) => {
  tab.addEventListener("click", () => {
    document.querySelectorAll(".tab").forEach((item) => item.classList.remove("active"));
    document.querySelectorAll(".view").forEach((item) => item.classList.remove("active"));
    tab.classList.add("active");
    document.getElementById(tab.dataset.view).classList.add("active");
  });
});

document.querySelectorAll(".promptButton").forEach((button) => {
  button.addEventListener("click", () => {
    els.message.value = `${button.dataset.prompt} Use only verified local files for ${els.crop.value} in ${els.district.value}, Uttar Pradesh.`;
  });
});

els.sendButton.addEventListener("click", sendMessage);
els.refreshButton.addEventListener("click", loadHealth);
els.district.addEventListener("change", renderMissingDataState);
els.crop.addEventListener("change", renderMissingDataState);
els.season.addEventListener("change", renderMissingDataState);
renderMissingDataState();
loadHealth();
