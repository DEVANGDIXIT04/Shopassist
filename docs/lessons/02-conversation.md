# Lesson 02 – Conversation

## What you will learn
The API does not remember the previous call. ShopAssist remembers by keeping a `history` list and sending it again every time.

## Why it matters
A customer can say "I bought a jacket 20 days ago" and later ask "Can I still return it?" The second question only works if the first message is still in the request.

## File
[src/conversation.py](../../src/conversation.py)

Flow:
1. Add the customer message to `history`
2. Send system prompt + full `history`
3. Print the reply and input tokens
4. Add the assistant reply to `history`

## Run
```powershell
.\.venv\Scripts\python.exe src/conversation.py
```

## Success looks like
Three turns:
1. jacket bought 20 days ago
2. can I still return it?
3. what if I lost the receipt?

The second answer should still talk about the jacket. Input tokens should grow on each turn, because the whole history is resent.

## Exercise
Comment out `history.append({"role": "assistant", "content": reply})` and run again. The later questions should get worse, because the model no longer sees its own earlier answers.
