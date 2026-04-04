from __future__ import annotations

from .base import BaseAgent, AgentResult


class AIAgent(BaseAgent):
    name = "ai"

    def can_handle(self, text: str) -> bool:
        keys = ["ai", "llm", "prompt", "model", "rag", "eval", "agent"]
        return any(k in text.lower() for k in keys)

    def run(self, text: str) -> AgentResult:
        return AgentResult(
            agent=self.name,
            message=(
                "AI Engineering Guidance:\n"
                "- Define task type: generation, classification, retrieval, or tool-use.\n"
                "- Set measurable metrics (latency, quality, cost).\n"
                "- Build eval set before large prompt/model changes.\n"
                "- Use guardrails for PII and policy constraints.\n"
                f"\nYour request: {text}"
            ),
        )
