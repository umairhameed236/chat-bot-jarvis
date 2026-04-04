from __future__ import annotations

from jarvis.agents.ai_agent import AIAgent
from jarvis.agents.base import AgentResult
from jarvis.agents.devops_agent import DevOpsAgent
from jarvis.agents.email_agent import EmailAgent
from jarvis.agents.motivation_agent import MotivationAgent
from jarvis.agents.self_improve_agent import SelfImproveAgent
from jarvis.agents.task_agent import TaskAgent
from jarvis.services.model_client import ModelClient
from jarvis.services.storage import Storage


class JarvisOrchestrator:
    def __init__(self, storage: Storage, model_client: ModelClient) -> None:
        self.storage = storage
        self.model = model_client
        self.agents = [
            TaskAgent(storage),
            DevOpsAgent(),
            AIAgent(),
            MotivationAgent(),
            EmailAgent(),
            SelfImproveAgent(),
        ]

    def handle(self, text: str) -> AgentResult:
        self.storage.add_memory("user", text)

        for agent in self.agents:
            if agent.can_handle(text):
                result = agent.run(text)
                self.storage.add_memory("assistant", result.message)
                return result

        context = "\n".join([f"{r}:{c}" for r, c in self.storage.recent_memory(6)])
        message = self.model.complete(
            system=(
                "You are Jarvis, a Windows-first personal assistant for DevOps, AI engineering, "
                "task management, and personal growth."
            ),
            user=f"Conversation context:\n{context}\n\nCurrent request:\n{text}",
        )
        result = AgentResult(agent="general", message=message)
        self.storage.add_memory("assistant", result.message)
        return result
