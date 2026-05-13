# EduGPT Local Database Schema

EduGPT uses SQLite as a reliable offline fallback and keeps PostgreSQL, MongoDB, ChromaDB, FAISS, and DuckDB as production expansion layers.

## SQLite Tables

`documents`

- `id`
- `filename`
- `content`
- `created_at`

`documents_fts`

- full-text index for offline fallback retrieval

`students`

- `id`
- `name`
- `level`
- `strengths`
- `weaknesses`
- `mastery_score`
- `created_at`

`memory_events`

- `id`
- `student_id`
- `event_type`
- `subject`
- `summary`
- `created_at`

`agent_logs`

- `id`
- `agent`
- `task`
- `status`
- `detail`
- `created_at`

## Production Stores

- PostgreSQL: users, LMS, courses, assignments, exams, RBAC, audit metadata.
- MongoDB: flexible classroom events, research notebooks, workflow run payloads.
- ChromaDB/FAISS: local vector memory, private knowledge spaces, semantic retrieval.
- DuckDB: offline analytics, exam heatmaps, classroom reports, model benchmarks.
