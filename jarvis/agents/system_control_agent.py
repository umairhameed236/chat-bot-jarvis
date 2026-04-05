from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from .base import AgentResult, BaseAgent


class SystemControlAgent(BaseAgent):
    name = "system-control"

    def can_handle(self, text: str) -> bool:
        lowered = text.lower()
        keys = ["open youtube", "open chrome", "open word", "start writing", "launch"]
        return any(k in lowered for k in keys)

    def _open_windows(self, target: str) -> None:
        subprocess.Popen(["cmd", "/c", "start", "", target], shell=False)

    def run(self, text: str) -> AgentResult:
        if not sys.platform.startswith("win"):
            return AgentResult(
                self.name,
                "System control actions are available on Windows. I can still prepare your writing draft text.",
            )

        lowered = text.lower()

        if "youtube" in lowered:
            self._open_windows("chrome https://www.youtube.com")
            return AgentResult(self.name, "Opening YouTube in Chrome.")

        if "open chrome" in lowered:
            self._open_windows("chrome")
            return AgentResult(self.name, "Opening Chrome.")

        if "open word" in lowered or "start writing" in lowered:
            draft_text = text
            trigger = "start writing"
            idx = lowered.find(trigger)
            if idx >= 0:
                remainder = text[idx + len(trigger) :].strip(" :,-")
                if remainder:
                    draft_text = remainder

            draft_dir = Path.home() / "Documents" / "JarvisDrafts"
            draft_dir.mkdir(parents=True, exist_ok=True)
            draft_file = draft_dir / "jarvis_draft.txt"
            draft_file.write_text(draft_text + "\n", encoding="utf-8")

            # Opens Microsoft Word when available; falls back to opening the draft in default app.
            try:
                self._open_windows("winword")
                return AgentResult(
                    self.name,
                    f"Opening Microsoft Word. I also saved your draft text at {draft_file}.",
                )
            except Exception:
                self._open_windows(str(draft_file))
                return AgentResult(
                    self.name,
                    f"Word is unavailable, so I opened your draft file at {draft_file}.",
                )

        return AgentResult(
            self.name,
            "I can open YouTube in Chrome, open Chrome, and open Word/start a writing draft.",
        )
