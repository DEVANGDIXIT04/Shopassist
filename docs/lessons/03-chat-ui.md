# Lesson 03 – Chat UI

## What you will learn
The browser never calls the model. It posts to our server. The server keeps `history`, calls Grok, and returns JSON.

## Why it matters
This is the shape of a real support app:
- Browser: customer types a message
- Our server: `app.py` owns history and the API key
- Model API: writes the reply

## Files
- [src/app.py](../../src/app.py)
- [src/static/index.html](../../src/static/index.html)

`POST /chat` receives `{"text": "..."}` and returns `{"reply": "...", "input_tokens": 123}`.

## Run
```powershell
.\.venv\Scripts\python.exe -m uvicorn app:app --app-dir src --port 8000
```

Open http://127.0.0.1:8000

## Success looks like
1. Send: `I bought a jacket 20 days ago.`
2. Send: `Can I still return it?`
3. The second reply still knows about the jacket
4. Input tokens on the second reply are higher than the first

The bar at the bottom shows the path: Browser -> Our server -> Grok API.

## Exercise
Open a second browser tab and send a new message. In this lesson there is one shared `history` on the server, so the two tabs are not separate customers yet. Later lessons can split history per session.
