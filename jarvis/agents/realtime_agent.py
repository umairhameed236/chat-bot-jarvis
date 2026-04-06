from __future__ import annotations

from .base import AgentResult, BaseAgent
from jarvis.services.realtime import get_realtime_snapshot


class RealtimeAgent(BaseAgent):
    name = "realtime"

    def can_handle(self, text: str) -> bool:
        lowered = text.lower()
        keys = ["date", "time", "today", "day", "location", "where am i", "current time"]
        return any(k in lowered for k in keys)

    def run(self, text: str) -> AgentResult:
        snap = get_realtime_snapshot()
        return AgentResult(
            self.name,
            (
                "Real-time status:\n"
                f"- Date/Time: {snap.iso_time}\n"
                f"- Day: {snap.weekday}\n"
                f"- Timezone: {snap.timezone}\n"
                f"- Approximate location: {snap.location}"
            ),
        )
