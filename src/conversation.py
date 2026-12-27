"""
ShopAssist – conversation lives in our code.

The API has no memory. Each call must resend the full history.
Grok can store replies on its servers; we set store=False so
the history list below is the only memory.
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("XAI_API_KEY")
if not api_key:
    raise SystemExit("Missing XAI_API_KEY. Copy .env.example to .env and add your key.")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.grok.com/v1",
)

MODEL = "grok-4.3"
SYSTEM = (
    "You are ShopAssist, an online store's support assistant. "
    "Returns are accepted within 30 days of delivery. "
    "Answer in one or two sentences."
)


def ask(messages):
    response = client.responses.create(
        model=MODEL,
        max_output_tokens=400,
        store=False,
        input=[{"role": "system", "content": SYSTEM}, *messages],
    )
    if response.status != "completed":
        raise RuntimeError("Reply not finished: " + str(response.status))
    reply = response.output_text
    print(reply)
    print("input tokens:", response.usage.input_tokens)
    return reply


history = []


def say(text):
    print("Customer:", text)
    history.append({"role": "user", "content": text})
    reply = ask(history)
    history.append({"role": "assistant", "content": reply})
    print("---")


say("I bought a jacket 20 days ago.")
say("Can I still return it?")
say("And if I lost the receipt?")
