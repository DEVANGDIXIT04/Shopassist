# ShopAssist – Online Store Support Assistant

Step-by-step rebuild of the CCDV-F ShopAssist project, using **Grok** instead of Claude.

## Goal
A store support assistant that can:
- Look up orders
- Check stock
- Answer policy questions
- Escalate when needed

## Setup
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```
Put your key in `.env` after `XAI_API_KEY=`. Never commit `.env`.

## Run
```
.\.venv\Scripts\python.exe src/first_request.py
.\.venv\Scripts\python.exe src/conversation.py
.\.venv\Scripts\python.exe -m uvicorn app:app --app-dir src --port 8000
```
Then open http://127.0.0.1:8000

## Current status
- First request works
- Conversation exercise written
- Chat UI written

