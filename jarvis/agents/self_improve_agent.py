from __future__ import annotations

from .base import BaseAgent, AgentResult


class SelfImproveAgent(BaseAgent):
    name = "self-improve"

    def can_handle(self, text: str) -> bool:
        keys = ["improve yourself", "edit your code", "self improve", "upgrade jarvis", "refactor"]
        return any(k in text.lower() for k in keys)

    def run(self, text: str) -> AgentResult:
        proposal = (
            "Self-improvement mode enabled.\n"
            "I can propose patch plans for these areas:\n"
            "- New integrations (GitHub, Jira, Slack)\n"
            "- Better memory and retrieval\n"
            "- Safer command execution policies\n"
            "- Higher quality prompts and eval tests\n\n"
            "Reply with: `upgrade jarvis: <goal>` and I will generate an implementation plan + patch outline."
        )
        return AgentResult(self.name, proposal)
