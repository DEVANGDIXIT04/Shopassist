# Lesson 04 – Prompt rules vs code rules

## What you will learn
A system prompt can ask the model to behave. Only code can guarantee a rule.

## Why it matters
"Do not refund until the customer is verified" is too important to leave as a polite request. If the model ignores the prompt, money can still move. ShopAssist checks refund words in Python before it calls the model.

## File
[src/rules.py](../../src/rules.py)

Two gates:
1. Prompt: help only with orders, returns, and refunds
2. Code: if the message asks for a refund and `verified` is false, do not call the model

## Run
```powershell
.\.venv\Scripts\python.exe src/rules.py
```

## Success looks like
1. Poem request: the model should refuse, because of the system prompt. It might still write a poem. That is why a prompt is not a guarantee.
2. Refund before verify: printed by our code, `Please confirm the email of your order first.` The model is not called.
3. Refund after `verified = True`: the model answers.

## Exercise
Set `verified = True` at the top and run again. The second message should now reach the model. That shows the refund gate is in our code, not in the prompt.
