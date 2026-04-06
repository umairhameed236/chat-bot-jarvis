from __future__ import annotations

import argparse

from rich.console import Console

from jarvis.config import get_settings
from jarvis.orchestrator import JarvisOrchestrator
from jarvis.services.model_client import ModelClient
from jarvis.services.storage import Storage
from jarvis.services.voice import speak, listen


def run_cli(voice: bool = False) -> None:
    settings = get_settings()
    storage = Storage(settings.db_path)
    orchestrator = JarvisOrchestrator(
        storage=storage,
        model_client=ModelClient(
            settings.model_provider,
            settings.model_name,
            api_key=settings.openai_api_key,
            base_url=settings.openai_base_url,
        ),
    )

    console = Console()
    console.print(f"[bold cyan]{settings.name} ready.[/bold cyan] Type `exit` to quit.")
    briefing = orchestrator.startup_briefing()
    console.print(f"[blue]{briefing}[/blue]")
    if voice or settings.voice_enabled:
        speak(briefing, profile=settings.voice_profile)
    for action in orchestrator.startup_actions(play_music=settings.startup_music_enabled):
        result = orchestrator.handle(action)
        console.print(f"[green]{settings.name} ({result.agent}) >[/green] {result.message}")

    while True:
        user_input = listen().strip() if voice else input("You > ").strip()
        if not user_input:
            if voice:
                console.print("[yellow]No voice input captured. Try again.[/yellow]")
            continue
        if user_input.lower() in {"exit", "quit"}:
            console.print("Goodbye.")
            break

        result = orchestrator.handle(user_input)
        console.print(f"[green]{settings.name} ({result.agent}) >[/green] {result.message}")
        if voice or settings.voice_enabled:
            speak(result.message, profile=settings.voice_profile)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Jarvis CLI")
    parser.add_argument("--voice", action="store_true", help="Enable microphone input mode")
    args = parser.parse_args()
    run_cli(voice=args.voice)


if __name__ == "__main__":
    main()
