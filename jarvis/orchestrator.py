from __future__ import annotations

from jarvis.agents.ai_agent import AIAgent
from jarvis.agents.base import AgentResult
from jarvis.agents.devops_agent import DevOpsAgent
from jarvis.agents.email_agent import EmailAgent
from jarvis.agents.motivation_agent import MotivationAgent
from jarvis.agents.self_improve_agent import SelfImproveAgent
from jarvis.agents.system_control_agent import SystemControlAgent
from jarvis.agents.task_agent import TaskAgent
from jarvis.services.model_client import ModelClient
from jarvis.services.storage import Storage
from jarvis.services.tips import HEALTH_TIPS, MOTIVATION_TIPS, pick_daily_tip
from jarvis.services.weather import get_weather_summary


class JarvisOrchestrator:
    def __init__(self, storage: Storage, model_client: ModelClient) -> None:
        self.storage = storage
        self.model = model_client
        self.agents = [
            TaskAgent(storage),
            SystemControlAgent(),
            DevOpsAgent(),
            AIAgent(),
            MotivationAgent(),
            EmailAgent(),
            SelfImproveAgent(),
        ]

    def startup_briefing(self, location: str = "New York") -> str:
        weather = get_weather_summary(location)
        weather_line = (
            f"{weather.location}: {weather.temp_c}°C, {weather.description}, humidity {weather.humidity}%."
            if weather
            else "Weather service unavailable right now."
        )

        tasks = self.storage.recent_tasks(limit=5)
        if tasks:
            task_lines = "\n".join([f"- #{t.id} [{t.status}] {t.title}" for t in tasks])
        else:
            task_lines = "- No active tasks yet."

        motivation_tip = pick_daily_tip(MOTIVATION_TIPS)
        health_tip = pick_daily_tip(HEALTH_TIPS)

        return (
            "Startup briefing:\n"
            f"Weather: {weather_line}\n"
            "Recent tasks:\n"
            f"{task_lines}\n"
            f"Motivation tip: {motivation_tip}\n"
            f"Health tip: {health_tip}"
        )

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
