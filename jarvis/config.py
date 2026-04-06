from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    name: str = os.getenv("JARVIS_NAME", "Jarvis")
    model_provider: str = os.getenv("JARVIS_MODEL_PROVIDER", "local")
    model_name: str = os.getenv("JARVIS_MODEL_NAME", "gpt-oss")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    openai_base_url: str = os.getenv("OPENAI_BASE_URL", "")
    voice_enabled: bool = os.getenv("JARVIS_VOICE_ENABLED", "false").lower() == "true"
    voice_profile: str = os.getenv("JARVIS_VOICE_PROFILE", "jarvis")
    db_path: str = os.getenv("JARVIS_DB_PATH", "jarvis.db")
    email_imap_host: str = os.getenv("EMAIL_IMAP_HOST", "")
    email_smtp_host: str = os.getenv("EMAIL_SMTP_HOST", "")
    email_address: str = os.getenv("EMAIL_ADDRESS", "")
    email_password: str = os.getenv("EMAIL_PASSWORD", "")
    startup_music_enabled: bool = os.getenv("JARVIS_STARTUP_MUSIC_ENABLED", "true").lower() == "true"


def get_settings() -> Settings:
    return Settings()
