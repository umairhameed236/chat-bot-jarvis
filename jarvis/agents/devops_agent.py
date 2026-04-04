from __future__ import annotations

from .base import BaseAgent, AgentResult


class DevOpsAgent(BaseAgent):
    name = "devops"

    def can_handle(self, text: str) -> bool:
        keys = ["devops", "kubernetes", "docker", "pipeline", "terraform", "incident", "ci/cd"]
        return any(k in text.lower() for k in keys)

    def run(self, text: str) -> AgentResult:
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
