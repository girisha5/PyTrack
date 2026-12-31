import sqlite3
from typing import List, Optional
from .models import Task


class TaskDatabase:
    def __init__(self, db_path: str = "pytrack.db") -> None:
        self.db_path = db_path
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    priority INTEGER NOT NULL DEFAULT 2,
                    status TEXT NOT NULL DEFAULT 'PENDING'
                )
                """
            )

    def add_task(self, title: str, priority: int = 2) -> Task:
        task = Task(title=title.strip(), priority=priority, status="PENDING")
        task.validate()
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO tasks (title, priority, status) VALUES (?, ?, ?)",
                (task.title, task.priority, task.status),
            )
            task.task_id = cur.lastrowid
        return task

    def list_tasks(self, status: Optional[str] = None) -> List[Task]:
        query = "SELECT id, title, priority, status FROM tasks"
        params = ()
        if status:
            query += " WHERE status = ?"
            params = (status.upper(),)
        query += " ORDER BY priority ASC, id ASC"

        with self._connect() as conn:
            rows = conn.execute(query, params).fetchall()
        return [
            Task(
                task_id=row["id"],
                title=row["title"],
                priority=row["priority"],
                status=row["status"],
            )
            for row in rows
        ]

    def update_status(self, task_id: int, status: str) -> bool:
        status = status.upper()
        if status not in ("PENDING", "DONE"):
            raise ValueError("Status must be PENDING or DONE.")
        with self._connect() as conn:
            cur = conn.execute(
                "UPDATE tasks SET status = ? WHERE id = ?",
                (status, task_id),
            )
            return cur.rowcount > 0

    def delete_task(self, task_id: int) -> bool:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            return cur.rowcount > 0
