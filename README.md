# ShopAssist

A step-by-step tutorial: build a store support assistant from one API call to a chat app.

ShopAssist answers customer questions. Later lessons add order lookup, tools, and safety checks. The model does not look up store data by itself. Our code does that.

This repo uses the Grok API. The same ideas apply to other model APIs.

## What you will build
- Look up orders
- Check stock
- Answer policy questions
- Escalate when needed

## Setup
Full setup notes: [docs/SETUP.md](docs/SETUP.md)

```powershell
git clone https://github.com/DEVANGDIXIT04/Shopassist.git
cd Shopassist
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
```

Put your key in `.env` after `XAI_API_KEY=`. Never commit `.env`.

On Windows, call the venv Python directly. `activate` can fail if PowerShell blocks scripts.

## Lessons

Do them in order.

| Lesson | What you learn | Run |
| --- | --- | --- |
| [01 First request](docs/lessons/01-first-request.md) | One API call, reply, status, tokens | `.\.venv\Scripts\python.exe src/first_request.py` |
| [02 Conversation](docs/lessons/02-conversation.md) | The API has no memory; our `history` list does | `.\.venv\Scripts\python.exe src/conversation.py` |
| [03 Chat UI](docs/lessons/03-chat-ui.md) | Browser talks to our server, not to the model | `.\.venv\Scripts\python.exe -m uvicorn app:app --app-dir src --port 8000` |
| [04 Prompt vs code rules](docs/lessons/04-prompt-vs-code-rules.md) | A prompt asks; code guarantees | `.\.venv\Scripts\python.exe src/rules.py` |
| [05 Evaluate a prompt](docs/lessons/05-evaluate-prompt.md) | Score a prompt change on a test set | `.\.venv\Scripts\python.exe src/evaluate.py` |
| [06 Order lookup tool](docs/lessons/06-order-lookup-tool.md) | Grok asks; our code looks up the order | `.\.venv\Scripts\python.exe src/tool_call.py` |

Later lessons are listed in [docs/ROADMAP.md](docs/ROADMAP.md).

## Current status
- Lessons 01 to 06 are ready to run
