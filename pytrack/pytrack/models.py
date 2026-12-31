from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    title: str
    priority: int = 2
    status: str = "PENDING"
    task_id: Optional[int] = None

    def validate(self) -> None:
        if not self.title.strip():
            raise ValueError("Task title cannot be empty.")
        if self.priority not in (1, 2, 3):
            raise ValueError("Priority must be 1 (High), 2 (Medium), or 3 (Low).")
        if self.status not in ("PENDING", "DONE"):
            raise ValueError("Status must be PENDING or DONE.")
