# Lesson 06 – Order lookup tool

## What you will learn
Grok cannot see the orders file. It can only ask for a tool. Our code runs `lookup_order` and sends the facts back.

## Why it matters
In Lesson 01 we typed the policy into the question. A real order has a delivery date. That fact lives in [data/orders.json](../../data/orders.json). The model must ask, and our code must answer.

## Files
- [src/tool_call.py](../../src/tool_call.py)
- [data/orders.json](../../data/orders.json)

Flow:
1. Send the customer question plus the `lookup_order` tool definition
2. If Grok returns a `function_call`, run the Python function
3. Send the tool result back
4. Print the final answer

Only the signed-in customer can see their order. A missing order returns `{"found": false}`.

## Run
```powershell
.\.venv\Scripts\python.exe src/tool_call.py
```

## Success looks like
- `Grok asks for: lookup_order {'order_id': 'ORD-12345678'}`
- our code returns jacket, delivered, 20 days ago
- the final reply says the jacket can still be returned

## Exercise
Change the question to `ORD-00000000`. The tool should return `found: false`, and the reply should not invent a delivery date.
