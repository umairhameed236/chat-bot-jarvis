from __future__ import annotations

from dataclasses import dataclass


@dataclass
class AgentResult:
    agent: str
    message: str


class BaseAgent:
    name: str = "base"

    def can_handle(self, text: str) -> bool:
        raise NotImplementedError

    def run(self, text: str) -> AgentResult:
        raise NotImplementedError
