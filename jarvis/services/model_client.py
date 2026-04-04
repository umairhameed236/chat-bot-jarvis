from __future__ import annotations


class ModelClient:
    """Simple placeholder model client.

    Replace with OpenAI / local LLM integrations for production.
    """

    def __init__(self, provider: str, model_name: str) -> None:
        self.provider = provider
        self.model_name = model_name

    def complete(self, system: str, user: str) -> str:
        return (
            f"[{self.provider}:{self.model_name}]\n"
            f"System context: {system[:180]}\n"
            f"Response draft for: {user[:500]}\n\n"
            "(Plug your preferred LLM API here for real completions.)"
        )
