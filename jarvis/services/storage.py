from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Task:
    id: int
    title: str
    status: str


class Storage:
    def __init__(self, db_path: str) -> None:
        self.db_path = Path(db_path)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'open'
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS memory (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS preferences (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    value TEXT NOT NULL,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

    def add_task(self, title: str) -> Task:
        with self._connect() as conn:
            cur = conn.execute("INSERT INTO tasks(title, status) VALUES(?, 'open')", (title,))
            task_id = cur.lastrowid
        return Task(id=task_id, title=title, status="open")

    def list_tasks(self) -> list[Task]:
        with self._connect() as conn:
            rows = conn.execute("SELECT id, title, status FROM tasks ORDER BY id DESC").fetchall()
        return [Task(id=r[0], title=r[1], status=r[2]) for r in rows]

    def recent_tasks(self, limit: int = 5) -> list[Task]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, title, status FROM tasks ORDER BY id DESC LIMIT ?", (limit,)
            ).fetchall()
        return [Task(id=r[0], title=r[1], status=r[2]) for r in rows]

    def complete_task(self, task_id: int) -> bool:
        with self._connect() as conn:
            cur = conn.execute("UPDATE tasks SET status='done' WHERE id=?", (task_id,))
            return cur.rowcount > 0

    def add_memory(self, role: str, content: str) -> None:
        with self._connect() as conn:
            conn.execute("INSERT INTO memory(role, content) VALUES(?, ?)", (role, content))

    def recent_memory(self, limit: int = 10) -> list[tuple[str, str]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT role, content FROM memory ORDER BY id DESC LIMIT ?", (limit,)
            ).fetchall()
        return [(r[0], r[1]) for r in reversed(rows)]

    def add_preference(self, category: str, value: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO preferences(category, value) VALUES(?, ?)",
                (category, value),
            )

    def top_preferences(self, limit: int = 5) -> list[tuple[str, int]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT value, COUNT(*) as c
                FROM preferences
                GROUP BY value
                ORDER BY c DESC, value ASC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
        return [(r[0], r[1]) for r in rows]
