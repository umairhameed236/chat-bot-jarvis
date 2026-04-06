from __future__ import annotations

from jarvis.agents.ai_agent import AIAgent
from jarvis.agents.base import AgentResult
from jarvis.agents.devops_agent import DevOpsAgent
from jarvis.agents.email_agent import EmailAgent
from jarvis.agents.motivation_agent import MotivationAgent
from jarvis.agents.realtime_agent import RealtimeAgent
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
            RealtimeAgent(),
            SystemControlAgent(),
            DevOpsAgent(model_client),
            AIAgent(),
            MotivationAgent(model_client),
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
        tastes = self.storage.top_preferences(limit=3)
        taste_line = ", ".join([f"{name} ({count})" for name, count in tastes]) if tastes else "Learning your style..."

        return (
            "Startup briefing:\n"
            f"Weather: {weather_line}\n"
            "Recent tasks:\n"
            f"{task_lines}\n"
            f"Learning profile: {taste_line}\n"
            f"Motivation tip: {motivation_tip}\n"
            f"Health tip: {health_tip}"
        )

    def startup_actions(self, play_music: bool = True) -> list[str]:
        actions: list[str] = []
        if play_music:
            actions.append("open youtube and play linkin park rock")
        return actions

    def _learn_preferences(self, text: str) -> None:
        lowered = text.lower()
        keywords = {
            "music:rock": ["rock", "linkin park"],
            "work:devops": ["kubernetes", "devops", "docker", "terraform", "pipeline"],
            "tool:word": ["word", "writing", "document"],
            "tool:notepad": ["notepad", "notes"],
            "topic:motivation": ["motivate", "discipline", "focus", "habit"],
        }
        for value, terms in keywords.items():
            if any(term in lowered for term in terms):
                self.storage.add_preference("interest", value)

    def _with_persona(self, message: str) -> str:
        return f"{message}\n\nNeed me to take the next step for you? (Jarvis humor mode: still cooler than your task list 😄)"

    def handle(self, text: str) -> AgentResult:
        self.storage.add_memory("user", text)
        self._learn_preferences(text)

        for agent in self.agents:
            if agent.can_handle(text):
                result = agent.run(text)
                result = AgentResult(agent=result.agent, message=self._with_persona(result.message))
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
        result = AgentResult(agent=result.agent, message=self._with_persona(result.message))
        self.storage.add_memory("assistant", result.message)
        return result
