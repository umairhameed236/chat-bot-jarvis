from __future__ import annotations

from functools import lru_cache


def _pick_voice(engine, profile: str) -> None:
    """Pick a SAPI voice profile on Windows.

    `jarvis` profile prefers deeper English male voices.
    """
    try:
        voices = engine.getProperty("voices")
        wanted = ["david", "mark", "guy", "english"] if profile == "jarvis" else [profile.lower()]

        for voice in voices:
            hay = f"{getattr(voice, 'name', '')} {getattr(voice, 'id', '')}".lower()
            if all(token in hay for token in wanted[:1]) or any(token in hay for token in wanted):
                engine.setProperty("voice", voice.id)
                return
    except Exception:
        return


@lru_cache(maxsize=2)
def _engine(profile: str):
    import pyttsx3

    engine = pyttsx3.init()
    _pick_voice(engine, profile)
    engine.setProperty("rate", 178)
    return engine


def speak(text: str, profile: str = "jarvis") -> None:
    try:
        engine = _engine(profile)
        engine.say(text)
        engine.runAndWait()
    except Exception:
        # Voice is optional; fail silently to keep core assistant usable.
        pass


def listen() -> str:
    try:
        import speech_recognition as sr

        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=6, phrase_time_limit=20)
        return recognizer.recognize_google(audio)
    except Exception:
        return ""
