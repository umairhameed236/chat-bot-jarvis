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
    body {
      font-family: Inter, Arial, sans-serif;
      max-width: 980px; margin: 2rem auto; padding: 1rem;
      background: linear-gradient(135deg, #061019, #0b1c2b 40%, #0f2842);
      color: #e9f4ff;
    }
    .shell { border: 1px solid #214867; border-radius: 16px; padding: 1rem; backdrop-filter: blur(4px); background: rgba(4,13,20,0.72); }
    h1 { margin-bottom: 0.2rem; }
    #startup { border: 1px solid #2b638f; border-radius: 12px; min-height: 120px; padding: 1rem; margin-bottom: 1rem; white-space: pre-wrap; background: rgba(7,24,38,0.6); }
    #chat { border: 1px solid #2b638f; border-radius: 12px; min-height: 360px; padding: 1rem; overflow-y: auto; background: rgba(7,24,38,0.6); }
    .row { margin: 0.7rem 0; }
    .user { color: #87c7ff; }
    .jarvis { color: #8dffb3; white-space: pre-wrap; }
    form { display: flex; gap: 0.5rem; margin-top: 1rem; }
    input { flex: 1; padding: 0.8rem; border-radius: 8px; border: 1px solid #4382ac; background: #0e2537; color: #e9f4ff; }
    button { padding: 0.8rem 1rem; border-radius: 8px; border: 0; background: #114d7a; color: #fff; cursor: pointer; }
    button.secondary { background: #0d364f; }
    .hero { width: 100%; border-radius: 12px; margin-bottom: 1rem; border: 1px solid #2b638f; }
    a { color: #87c7ff; }
  </style>
</head>
<body>
  <div class='shell'>
    <img class='hero' src='https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1400&q=70' alt='Jarvis interface' />
    <h1>Jarvis Command Center</h1>
    <p>Local chat UI. Also available: <a href='/docs'>API Docs</a></p>
    <div id='startup'>Loading startup briefing...</div>
    <div id='chat'></div>
    <form id='f'>
      <input id='m' placeholder='Try: open youtube and play linkin park rock | open word/start writing | what is current time and location' />
      <button type='submit'>Send</button>
      <button class='secondary' id='mic' type='button'>🎤 Speak</button>
    </form>
  </div>

  <script>
    const startup = document.getElementById('startup');
    const chat = document.getElementById('chat');
    const form = document.getElementById('f');
    const input = document.getElementById('m');
    const mic = document.getElementById('mic');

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

    async function loadStartup() {
      const res = await fetch('/startup');
      const data = await res.json();
      startup.textContent = data.briefing;
    }

    mic.addEventListener('click', () => {
      const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
      if (!Recognition) {
        alert('Browser speech recognition is not supported here.');
        return;
      }
      const recog = new Recognition();
      recog.lang = 'en-US';
      recog.interimResults = false;
      recog.maxAlternatives = 1;
      recog.onresult = (event) => {
        input.value = event.results[0][0].transcript;
      };
      recog.start();
    });

    loadStartup();
  </script>
</body>
</html>
"""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "assistant": settings.name}


@app.get("/startup")
def startup() -> dict[str, str]:
    return {"briefing": orchestrator.startup_briefing()}


@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    result = orchestrator.handle(payload.message)
    return ChatResponse(agent=result.agent, reply=result.message)
