from __future__ import annotations

from .base import BaseAgent, AgentResult
from jarvis.services.storage import Storage


class TaskAgent(BaseAgent):
    name = "task-manager"

    def __init__(self, storage: Storage) -> None:
        self.storage = storage

    def can_handle(self, text: str) -> bool:
        lowered = text.lower()
        return lowered.startswith("task ") or lowered.startswith("todo ")

    def run(self, text: str) -> AgentResult:
        lowered = text.lower().strip()

        if lowered.startswith("task add "):
            title = text[9:].strip()
            task = self.storage.add_task(title)
            return AgentResult(self.name, f"Added task #{task.id}: {task.title}")

        if lowered.startswith("task done "):
            raw_id = lowered.replace("task done ", "").strip()
            if raw_id.isdigit() and self.storage.complete_task(int(raw_id)):
                return AgentResult(self.name, f"Marked task #{raw_id} as done.")
            return AgentResult(self.name, "Could not mark task done. Check the task id.")

        tasks = self.storage.list_tasks()
        if not tasks:
            return AgentResult(self.name, "No tasks yet. Use `task add <title>`.")

        lines = [f"#{t.id} [{t.status}] {t.title}" for t in tasks[:20]]
        return AgentResult(self.name, "Tasks:\n" + "\n".join(lines))
