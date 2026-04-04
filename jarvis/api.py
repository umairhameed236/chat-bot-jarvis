from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

from jarvis.config import get_settings
from jarvis.orchestrator import JarvisOrchestrator
from jarvis.services.model_client import ModelClient
from jarvis.services.storage import Storage

app = FastAPI(title="Jarvis API", version="1.0.0")

settings = get_settings()
storage = Storage(settings.db_path)
orchestrator = JarvisOrchestrator(storage, ModelClient(settings.model_provider, settings.model_name))


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    agent: str
    reply: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "assistant": settings.name}


@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    result = orchestrator.handle(payload.message)
    return ChatResponse(agent=result.agent, reply=result.message)
