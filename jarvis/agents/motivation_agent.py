from __future__ import annotations

import random

from .base import BaseAgent, AgentResult
from jarvis.services.model_client import ModelClient


class MotivationAgent(BaseAgent):
    name = "motivation"

    def __init__(self, model_client: ModelClient | None = None) -> None:
        self.model = model_client

    def can_handle(self, text: str) -> bool:
        keys = ["motivate", "motivation", "stuck", "discipline", "habit", "focus", "growth"]
        return any(k in text.lower() for k in keys)

    def run(self, text: str) -> AgentResult:
        if self.model and self.model.provider == "openai":
            generated = self.model.complete(
                system=(
                    "You are Jarvis. Give a short, energetic and fresh motivational response each time. "
                    "Avoid repeating yourself. Add one gentle humorous line."
                ),
                user=f"User message: {text}",
            )
            return AgentResult(agent=self.name, message=generated)

        openers = [
            "Progress beats perfection.",
            "Tiny steps create massive momentum.",
            "You don't need a perfect mood to do meaningful work.",
            "Discipline is just self-respect repeated.",
            "Win this hour, then win the next.",
        ]
        micro_actions = [
            "start a 10-minute sprint",
            "ship one rough draft",
            "close 3 tabs and finish one blocker",
            "write your first command/checklist line",
            "do one hard thing before notifications",
        ]
        humour = [
            "Your procrastination just asked for PTO—deny it.",
            "Future-you already sent a thank-you note.",
            "Even your coffee believes in this plan.",
            "Let's make your to-do list slightly less dramatic.",
        ]
        return AgentResult(
            agent=self.name,
            message=(
                f"{random.choice(openers)}\n"
                "Next move (15 minutes):\n"
                f"1) {random.choice(micro_actions).capitalize()}.\n"
                "2) Stay offline and focused.\n"
                "3) Report results and I will plan your next sprint.\n"
                f"\nHumour boost: {random.choice(humour)}\n"
                f"\nMission context: {text}"
            ),
        )
