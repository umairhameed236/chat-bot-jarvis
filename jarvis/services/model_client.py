from __future__ import annotations


class ModelClient:
    """Model client with local fallback and OpenAI support."""

    def __init__(
        self,
        provider: str,
        model_name: str,
        api_key: str = "",
        base_url: str = "",
    ) -> None:
        self.provider = provider.lower().strip()
        self.model_name = model_name
        self.api_key = api_key
        self.base_url = base_url

    def complete(self, system: str, user: str) -> str:
        if self.provider == "openai":
            return self._complete_openai(system, user)

        return (
            f"[{self.provider}:{self.model_name}]\n"
            f"System context: {system[:180]}\n"
            f"Response draft for: {user[:500]}\n\n"
            "(Set JARVIS_MODEL_PROVIDER=openai and OPENAI_API_KEY for real completions.)"
        )

    def _complete_openai(self, system: str, user: str) -> str:
        if not self.api_key:
            return "OpenAI provider selected but OPENAI_API_KEY is missing in .env"

        try:
            from openai import OpenAI

            kwargs: dict[str, str] = {"api_key": self.api_key}
            if self.base_url:
                kwargs["base_url"] = self.base_url

            client = OpenAI(**kwargs)
            response = client.responses.create(
                model=self.model_name,
                input=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
            )
            return (response.output_text or "").strip() or "No text returned from model."
        except Exception as exc:
            return f"OpenAI call failed: {exc}"
