from __future__ import annotations

from .base import BaseAgent, AgentResult
from jarvis.services.model_client import ModelClient


class DevOpsAgent(BaseAgent):
    name = "devops"

    def __init__(self, model_client: ModelClient | None = None) -> None:
        self.model = model_client

    def can_handle(self, text: str) -> bool:
        keys = ["devops", "kubernetes", "docker", "pipeline", "terraform", "incident", "ci/cd"]
        return any(k in text.lower() for k in keys)

    def run(self, text: str) -> AgentResult:
        if self.model and self.model.provider == "openai":
            response = self.model.complete(
                system=(
                    "You are Jarvis, a practical senior DevOps engineer. "
                    "Return actionable steps, command examples, risk notes, and rollback guidance."
                ),
                user=(
                    f"DevOps request:\n{text}\n\n"
                    "Format as:\n"
                    "1) Situation summary\n2) Step-by-step actions\n3) Commands\n4) Risk/rollback\n"
                ),
            )
            return AgentResult(agent=self.name, message=response)

        msg = (
            "DevOps Plan:\n"
            "1) Clarify environment (dev/stage/prod) and blast radius.\n"
            "2) Capture logs/metrics/traces.\n"
            "3) Propose rollback-first mitigation if prod is impacted.\n"
            "4) Draft commands with dry-run flags.\n\n"
            "Suggested command templates:\n"
            "- kubectl get pods -A\n"
            "- kubectl describe pod <pod> -n <namespace>\n"
            "- docker ps --format '{{.Names}}\\t{{.Status}}'\n"
            f"\nTask request: {text}"
        )
        return AgentResult(agent=self.name, message=msg)
