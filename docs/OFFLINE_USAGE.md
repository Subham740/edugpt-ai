# EduGPT Offline Usage Guide

1. Install Docker and load the EduGPT Docker images.
2. Copy `data`, `models`, `.env`, and `docker-compose.yml` onto the offline machine.
3. Run `docker-compose up --build`.
4. Open `http://localhost:3000`.
5. Upload local educational files with `POST /api/ingest` or place starter Markdown/TXT files in `data/knowledge_base`.
6. Ask EduGPT questions from the Tutor tab.

If Ollama or a selected model is missing, EduGPT still starts and returns local retrieval results plus clear setup guidance.

Recommended offline model mix:

- Low-memory edge: `tinyllama:1.1b-chat`, `phi3:mini`, `nomic-embed-text`
- Classroom laptop: `gemma2:2b-instruct`, `mistral:7b-instruct`
- Research workstation: `llama3.1:8b-instruct-q4_K_M`, `qwen2.5:7b-instruct`, `deepseek-r1:7b`
