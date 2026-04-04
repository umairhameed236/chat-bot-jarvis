from __future__ import annotations

from .base import BaseAgent, AgentResult


class EmailAgent(BaseAgent):
    name = "email"

    def can_handle(self, text: str) -> bool:
        keys = ["email", "mail", "inbox", "reply"]
        return any(k in text.lower() for k in keys)

    def run(self, text: str) -> AgentResult:
        return AgentResult(
            self.name,
            "Email agent is connected as a safe stub. Next step: configure IMAP/SMTP credentials and"
            " add explicit allow-list rules for send/reply actions.",
        )
