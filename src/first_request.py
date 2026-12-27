"""
ShopAssist – first request.

Lesson 01: send one question, then read the reply, status, and token usage.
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

QUESTION = (
    "A customer asks: can I return a jacket after 20 days? "
    "Our policy allows returns within 30 days. "
    "Answer the customer in two sentences."
)

response = client.responses.create(
    model=MODEL,
    max_output_tokens=300,
    store=False,
    input=QUESTION,
)

print(response.output_text)
print("status:", response.status)
print("usage:", response.usage.input_tokens, response.usage.output_tokens)
