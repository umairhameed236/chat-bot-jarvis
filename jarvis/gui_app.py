from __future__ import annotations

import threading
import tkinter as tk
from tkinter import scrolledtext

from jarvis.config import get_settings
from jarvis.orchestrator import JarvisOrchestrator
from jarvis.services.model_client import ModelClient
from jarvis.services.storage import Storage
from jarvis.services.voice import listen, speak


class JarvisDesktopApp:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.storage = Storage(self.settings.db_path)
        self.orchestrator = JarvisOrchestrator(
            storage=self.storage,
            model_client=ModelClient(
                self.settings.model_provider,
                self.settings.model_name,
                api_key=self.settings.openai_api_key,
                base_url=self.settings.openai_base_url,
            ),
        )

        self.root = tk.Tk()
        self.root.title(f"{self.settings.name} Desktop")
        self.root.geometry("980x700")
        self.root.configure(bg="#0b1c2b")

        self._build_ui()
        self._show_startup_briefing()

    def _build_ui(self) -> None:
        title = tk.Label(
            self.root,
            text=f"{self.settings.name} Command Center",
            fg="#c5e6ff",
            bg="#0b1c2b",
            font=("Segoe UI", 20, "bold"),
        )
        title.pack(anchor="w", padx=14, pady=(14, 4))

        subtitle = tk.Label(
            self.root,
            text="Windows GUI app • voice + automation commands • startup briefing",
            fg="#8db7d6",
            bg="#0b1c2b",
            font=("Segoe UI", 10),
        )
        subtitle.pack(anchor="w", padx=14, pady=(0, 12))

        self.briefing = tk.Label(
            self.root,
            justify="left",
            anchor="w",
            text="Loading startup briefing...",
            fg="#d6ecff",
            bg="#11344e",
            font=("Consolas", 10),
            padx=10,
            pady=10,
        )
        self.briefing.pack(fill="x", padx=14, pady=(0, 12))

        self.chat = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            bg="#081724",
            fg="#eaf6ff",
            insertbackground="#eaf6ff",
            font=("Consolas", 11),
            height=26,
        )
        self.chat.pack(fill="both", expand=True, padx=14)
        self.chat.config(state=tk.DISABLED)

        control_frame = tk.Frame(self.root, bg="#0b1c2b")
        control_frame.pack(fill="x", padx=14, pady=14)

        self.entry = tk.Entry(
            control_frame,
            bg="#0f2842",
            fg="#eaf6ff",
            insertbackground="#eaf6ff",
            relief=tk.FLAT,
            font=("Segoe UI", 11),
        )
        self.entry.pack(side="left", fill="x", expand=True, ipady=9)
        self.entry.bind("<Return>", self._on_send)

        send_btn = tk.Button(
            control_frame,
            text="Send",
            command=self._on_send,
            bg="#1c6699",
            fg="white",
            relief=tk.FLAT,
            padx=16,
        )
        send_btn.pack(side="left", padx=(8, 8))

        mic_btn = tk.Button(
            control_frame,
            text="🎤 Speak",
            command=self._on_mic,
            bg="#164765",
            fg="white",
            relief=tk.FLAT,
            padx=16,
        )
        mic_btn.pack(side="left")

    def _append(self, speaker: str, text: str, color: str) -> None:
        self.chat.config(state=tk.NORMAL)
        self.chat.insert(tk.END, f"{speaker}: ", ("speaker",))
        self.chat.insert(tk.END, text + "\n\n", (color,))
        self.chat.tag_config("speaker", foreground="#8fbfe0", font=("Segoe UI", 10, "bold"))
        self.chat.tag_config("user", foreground="#8ed0ff")
        self.chat.tag_config("assistant", foreground="#9df0b4")
        self.chat.see(tk.END)
        self.chat.config(state=tk.DISABLED)

    def _show_startup_briefing(self) -> None:
        briefing_text = self.orchestrator.startup_briefing()
        self.briefing.config(text=briefing_text)
        for action in self.orchestrator.startup_actions(play_music=self.settings.startup_music_enabled):
            result = self.orchestrator.handle(action)
            self._append(f"{self.settings.name} ({result.agent})", result.message, "assistant")
        if self.settings.voice_enabled:
            threading.Thread(
                target=speak,
                args=(briefing_text, self.settings.voice_profile),
                daemon=True,
            ).start()

    def _handle_message(self, message: str) -> None:
        result = self.orchestrator.handle(message)
        self.root.after(0, lambda: self._append(f"{self.settings.name} ({result.agent})", result.message, "assistant"))
        if self.settings.voice_enabled:
            threading.Thread(
                target=speak,
                args=(result.message, self.settings.voice_profile),
                daemon=True,
            ).start()

    def _on_send(self, _event=None) -> None:
        message = self.entry.get().strip()
        if not message:
            return
        self.entry.delete(0, tk.END)
        self._append("You", message, "user")
        threading.Thread(target=self._handle_message, args=(message,), daemon=True).start()

    def _on_mic(self) -> None:
        self._append("System", "Listening...", "assistant")

        def _capture() -> None:
            message = listen().strip()
            if not message:
                self.root.after(0, lambda: self._append("System", "No voice input captured.", "assistant"))
                return
            self.root.after(0, lambda: self.entry.delete(0, tk.END))
            self.root.after(0, lambda: self.entry.insert(0, message))
            self.root.after(0, self._on_send)

        threading.Thread(target=_capture, daemon=True).start()

    def run(self) -> None:
        self.root.mainloop()


def main() -> None:
    app = JarvisDesktopApp()
    app.run()


if __name__ == "__main__":
    main()
