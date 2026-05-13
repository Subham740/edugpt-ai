import sqlite3
from pathlib import Path
from typing import Iterable


class LocalStore:
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _init(self) -> None:
        with self._connect() as db:
            db.execute(
                """
                CREATE TABLE IF NOT EXISTS documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    filename TEXT NOT NULL,
                    content TEXT NOT NULL,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            db.execute(
                """
                CREATE VIRTUAL TABLE IF NOT EXISTS documents_fts
                USING fts5(filename, content, content='documents', content_rowid='id')
                """
            )
            db.execute(
                """
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    level TEXT NOT NULL DEFAULT 'unknown',
                    strengths TEXT NOT NULL DEFAULT '',
                    weaknesses TEXT NOT NULL DEFAULT '',
                    mastery_score REAL NOT NULL DEFAULT 0,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            db.execute(
                """
                CREATE TABLE IF NOT EXISTS memory_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id INTEGER,
                    event_type TEXT NOT NULL,
                    subject TEXT NOT NULL DEFAULT '',
                    summary TEXT NOT NULL,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY(student_id) REFERENCES students(id)
                )
                """
            )
            db.execute(
                """
                CREATE TABLE IF NOT EXISTS agent_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    agent TEXT NOT NULL,
                    task TEXT NOT NULL,
                    status TEXT NOT NULL,
                    detail TEXT NOT NULL DEFAULT '',
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

    def document_count(self) -> int:
        with self._connect() as db:
            row = db.execute("SELECT COUNT(*) AS total FROM documents").fetchone()
            return int(row["total"])

    def student_count(self) -> int:
        with self._connect() as db:
            row = db.execute("SELECT COUNT(*) AS total FROM students").fetchone()
            return int(row["total"])

    def memory_count(self) -> int:
        with self._connect() as db:
            row = db.execute("SELECT COUNT(*) AS total FROM memory_events").fetchone()
            return int(row["total"])

    def agent_log_count(self) -> int:
        with self._connect() as db:
            row = db.execute("SELECT COUNT(*) AS total FROM agent_logs").fetchone()
            return int(row["total"])

    def add_document(self, filename: str, content: str) -> int:
        with self._connect() as db:
            cursor = db.execute(
                "INSERT INTO documents (filename, content) VALUES (?, ?)",
                (filename, content),
            )
            row_id = int(cursor.lastrowid)
            db.execute(
                "INSERT INTO documents_fts(rowid, filename, content) VALUES (?, ?, ?)",
                (row_id, filename, content),
            )
            return row_id

    def search(self, query: str, limit: int = 5) -> list[dict[str, str]]:
        tokens = []
        for token in query.split():
            cleaned_token = "".join(character for character in token if character.isalnum())
            if len(cleaned_token) > 2:
                tokens.append(cleaned_token)
        cleaned = " OR ".join(tokens)
        if not cleaned:
            return []
        with self._connect() as db:
            rows: Iterable[sqlite3.Row] = db.execute(
                """
                SELECT filename, snippet(documents_fts, 1, '[', ']', '...', 24) AS excerpt
                FROM documents_fts
                WHERE documents_fts MATCH ?
                LIMIT ?
                """,
                (cleaned, limit),
            )
            return [{"filename": row["filename"], "excerpt": row["excerpt"]} for row in rows]

    def seed_from_directory(self, directory: Path) -> int:
        if self.document_count() > 0 or not directory.exists():
            return 0

        inserted = 0
        for path in directory.rglob("*"):
            if path.suffix.lower() not in {".txt", ".md"}:
                continue
            content = path.read_text(encoding="utf-8")
            self.add_document(str(path.relative_to(directory)), content)
            inserted += 1
        return inserted
