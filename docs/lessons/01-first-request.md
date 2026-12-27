# Lesson 01 – First request

## What you will learn
How to send one question to the model from Python and read three things back:
- the reply text
- `status`
- token usage

## Why it matters
Every later ShopAssist feature starts with this one call. If the reply is cut off, `status` will not be `completed`. Code must check that before showing text to a customer.

## File
[src/first_request.py](../../src/first_request.py)

The important call:
```python
response = client.responses.create(
    model=MODEL,
    max_output_tokens=300,
    store=False,
    input=QUESTION,
)
```

- `model` picks which Grok model answers
- `max_output_tokens` is a ceiling, not a target
- `store=False` keeps the request off the provider's stored history
- the API key is read from `.env`, not written in the file

## Run
```powershell
.\.venv\Scripts\python.exe src/first_request.py
```

## Success looks like
- two sentences answering the jacket return question
- `status: completed`
- two usage numbers: input tokens, then output tokens

Token counts will not match another model or another person's run. Compare the pattern, not the exact numbers.

## Exercise
1. Change `max_output_tokens` to `20` and run again.
2. Check `status`. It should become `incomplete` if the reply was cut.
3. Put `300` back before Lesson 02.
