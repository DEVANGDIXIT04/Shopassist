"""
ShopAssist – first tool call.

Lesson 06: Grok asks for lookup_order. Our code runs it and sends the result back.
The model never opens the orders file itself.
"""

import json
import os
from pathlib import Path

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
    "Use lookup_order when the customer asks about a specific order. "
    "Answer in one or two sentences."
)

# The signed-in customer. The app knows this, not the model.
CUSTOMER_ID = "CUS-1001"
ORDERS = json.loads(
    (Path(__file__).parent.parent / "data" / "orders.json").read_text(encoding="utf-8")
)

TOOLS = [
    {
        "type": "function",
        "name": "lookup_order",
        "description": (
            "Look up an order by its ID. Returns the item, the status, "
            "and how many days ago it was delivered."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "string",
                    "description": "The order ID, like ORD-12345678",
                }
            },
            "required": ["order_id"],
        },
    }
]


def lookup_order(order_id):
    order = ORDERS.get(order_id)
    # Someone else's order looks the same as a missing one.
    if order is None or order["customer_id"] != CUSTOMER_ID:
        return {"found": False}
    facts = {k: v for k, v in order.items() if k != "customer_id"}
    facts["found"] = True
    return facts


def ask(input_items):
    response = client.responses.create(
        model=MODEL,
        max_output_tokens=400,
        store=False,
        input=input_items,
        tools=TOOLS,
    )
    if response.status != "completed":
        raise RuntimeError("Reply not finished: " + str(response.status))
    return response


question = "Can I still return the jacket from order ORD-12345678?"
history = [
    {"role": "system", "content": SYSTEM},
    {"role": "user", "content": question},
]

response = ask(history)
tool_outputs = []

for item in response.output:
    if item.type != "function_call":
        continue
    args = json.loads(item.arguments)
    print("Grok asks for:", item.name, args)
    if item.name != "lookup_order":
        result = {"found": False, "error": "unknown tool"}
    else:
        result = lookup_order(args.get("order_id"))
    print("our code returns:", result)
    history.append(
        {
            "type": "function_call",
            "call_id": item.call_id,
            "name": item.name,
            "arguments": item.arguments,
        }
    )
    tool_outputs.append(
        {
            "type": "function_call_output",
            "call_id": item.call_id,
            "output": json.dumps(result),
        }
    )

if tool_outputs:
    history.extend(tool_outputs)
    response = ask(history)
else:
    print("Grok answered without calling a tool.")

print(response.output_text)
