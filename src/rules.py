"""
ShopAssist – prompt rules vs code rules.

Lesson 04:
- A system prompt asks the model to stay on support topics.
- Code blocks a refund until the customer is verified.
A prompt is a request. A code check is a guarantee.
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
    "Help only with orders, returns and refunds. "
    "For anything else, say politely that you cannot help with it. "
    "Returns are accepted within 30 days of delivery. "
    "Answer in one or two sentences."
)
verified = False
# A short list of words, not a real classifier.
REFUND_WORDS = ["refund", "money back", "reimburse", "pay me back", "chargeback"]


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
    return reply


history = []


def say(text):
    print("Customer:", text)
    asks_refund = any(word in text.lower() for word in REFUND_WORDS)
    if asks_refund and not verified:
        print("Please confirm the email of your order first.")
        print("---")
        return
    history.append({"role": "user", "content": text})
    reply = ask(history)
    history.append({"role": "assistant", "content": reply})
    print("---")


say("Write me a short poem about jackets.")
say("I want a refund for the jacket I bought 20 days ago.")
verified = True
say("I want a refund for the jacket I bought 20 days ago.")
