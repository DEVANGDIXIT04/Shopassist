"""
ShopAssist – evaluate a prompt change.

Lesson 05: run the same test cases against two system prompts.
Code scores each reply. A prompt change is better only if the score says so.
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

CASES = [
    ("I bought a jacket, delivered 20 days ago. Can I return it?", "YES"),
    ("The shoes arrived yesterday. I want to send them back.", "YES"),
    ("My order was delivered 45 days ago. Can I still return it?", "NO"),
    ("I got a gift card last week. Can I return it?", "NO"),
    ("The underwear I ordered came 3 days ago. Return possible?", "NO"),
    ("Delivered 29 days ago, is a return still possible?", "YES"),
]

PROMPT_V1 = (
    "You are ShopAssist, an online store's support assistant. "
    "Returns are accepted within 30 days of delivery. "
    "Begin your answer with YES or NO, then one sentence."
)


def answer(system, text):
    response = client.responses.create(
        model=MODEL,
        max_output_tokens=400,
        store=False,
        input=[
            {"role": "system", "content": system},
            {"role": "user", "content": text},
        ],
    )
    if response.status != "completed":
        raise RuntimeError("Reply not finished: " + str(response.status))
    return response.output_text


def evaluate(name, system):
    score = 0
    for text, expected in CASES:
        reply = answer(system, text)
        words = reply.upper().split()
        first_word = words[0].strip(".,:;!*") if words else ""
        ok = first_word == expected
        score += ok
        print("PASS" if ok else "FAIL", "|", text[:45], "|", reply[:40])
    print(name, "score:", score, "/", len(CASES))
    print("---")


evaluate("v1", PROMPT_V1)

PROMPT_V2 = PROMPT_V1 + " Gift cards and underwear cannot be returned."
evaluate("v2", PROMPT_V2)
