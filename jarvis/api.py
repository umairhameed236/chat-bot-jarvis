from __future__ import annotations

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from jarvis.config import get_settings
from jarvis.orchestrator import JarvisOrchestrator
from jarvis.services.model_client import ModelClient
from jarvis.services.storage import Storage

app = FastAPI(title="Jarvis API", version="1.2.0")

settings = get_settings()
storage = Storage(settings.db_path)
orchestrator = JarvisOrchestrator(
    storage,
    ModelClient(
        settings.model_provider,
        settings.model_name,
        api_key=settings.openai_api_key,
        base_url=settings.openai_base_url,
    ),
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    agent: str
    reply: str


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return """
<!doctype html>
<html>
<head>
  <meta charset='utf-8' />
  <meta name='viewport' content='width=device-width, initial-scale=1' />
  <title>Jarvis Local Chat</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 900px; margin: 2rem auto; padding: 1rem; }
    h1 { margin-bottom: 0.2rem; }
    #chat { border: 1px solid #ccc; border-radius: 12px; min-height: 360px; padding: 1rem; overflow-y: auto; }
    .row { margin: 0.7rem 0; }
    .user { color: #1a73e8; }
    .jarvis { color: #188038; white-space: pre-wrap; }
    form { display: flex; gap: 0.5rem; margin-top: 1rem; }
    input { flex: 1; padding: 0.8rem; border-radius: 8px; border: 1px solid #bbb; }
    button { padding: 0.8rem 1rem; border-radius: 8px; border: 0; background: #111; color: #fff; cursor: pointer; }
  </style>
</head>
<body>
  <h1>Jarvis</h1>
  <p>Local chat UI. Also available: <a href='/docs'>API Docs</a></p>
  <div id='chat'></div>
  <form id='f'>
    <input id='m' placeholder='Ask Jarvis about DevOps, AI, tasks, motivation...' />
    <button type='submit'>Send</button>
  </form>

  <script>
    const chat = document.getElementById('chat');
    const form = document.getElementById('f');
    const input = document.getElementById('m');

    function add(role, text, cls) {
      const row = document.createElement('div');
      row.className = 'row ' + cls;
      row.textContent = role + ': ' + text;
      chat.appendChild(row);
      chat.scrollTop = chat.scrollHeight;
    }

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const message = input.value.trim();
      if (!message) return;
      add('You', message, 'user');
      input.value = '';

      const res = await fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message })
      });
      const data = await res.json();
      add(`Jarvis (${data.agent})`, data.reply, 'jarvis');
    });
  </script>
</body>
</html>
"""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "assistant": settings.name}


@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    result = orchestrator.handle(payload.message)
    return ChatResponse(agent=result.agent, reply=result.message)
