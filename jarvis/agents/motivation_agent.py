from __future__ import annotations

from .base import BaseAgent, AgentResult


class MotivationAgent(BaseAgent):
    name = "motivation"

    def can_handle(self, text: str) -> bool:
        keys = ["motivate", "motivation", "stuck", "discipline", "habit", "focus", "growth"]
        return any(k in text.lower() for k in keys)

    def run(self, text: str) -> AgentResult:
        return AgentResult(
            agent=self.name,
            message=(
                "You are not behind—you are in training.\n"
                "Next 15 minutes plan:\n"
                "1) Pick one high-impact action.\n"
                "2) Silence distractions.\n"
                "3) Execute a tiny, shippable step.\n"
                "4) Report back for the next sprint.\n"
                f"\nI believe you can finish: {text}"
            ),
        )
