"""
ShopAssist – chat UI talks to this server.

The browser never calls Grok. It POSTs to /chat.
This file keeps history and calls Grok, then returns JSON.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()

api_key = os.getenv("XAI_API_KEY")
if not api_key:
    raise SystemExit("Missing XAI_API_KEY. Copy .env.example to .env and add your key.")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.grok.com/v1",
)
app = FastAPI()

MODEL = "grok-4.3"
SYSTEM = (
    "You are ShopAssist, an online store's support assistant. "
    "Returns are accepted within 30 days of delivery. "
    "Answer in one or two sentences."
)
history = []
STATIC = Path(__file__).parent / "static"


class ChatIn(BaseModel):
    text: str


@app.post("/chat")
def chat(body: ChatIn):
    history.append({"role": "user", "content": body.text})
    response = client.responses.create(
        model=MODEL,
        max_output_tokens=400,
        store=False,
        input=[{"role": "system", "content": SYSTEM}, *history],
    )
    if response.status != "completed":
        history.pop()
        reply = (
            "Sorry, the reply was not finished ("
            + response.status
            + "). Please try again."
        )
        return {"reply": reply, "input_tokens": response.usage.input_tokens}

    reply = response.output_text
    history.append({"role": "assistant", "content": reply})
    return {"reply": reply, "input_tokens": response.usage.input_tokens}


app.mount("/", StaticFiles(directory=STATIC, html=True))
