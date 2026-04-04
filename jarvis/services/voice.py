from __future__ import annotations


def speak(text: str) -> None:
    try:
        import pyttsx3

        engine = pyttsx3.init()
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
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=15)
        return recognizer.recognize_google(audio)
    except Exception:
        return ""
