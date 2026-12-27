# Setup

You need Python 3.10 or newer and a Grok API key.

## 1. Clone
```powershell
git clone https://github.com/DEVANGDIXIT04/Shopassist.git
cd Shopassist
```

## 2. Create a virtual environment
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

macOS / Linux:
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## 3. Add your API key
```powershell
copy .env.example .env
```

macOS / Linux:
```bash
cp .env.example .env
```

Edit `.env`:
```
XAI_API_KEY=your_real_key
```

Get a key from the Grok console. API calls are paid. Set a spend limit first.

## 4. Never commit secrets
`.env` is gitignored. Do not paste the key into code, screenshots, or issues.

## 5. Run a lesson
Use the command in that lesson page. On Windows prefer:

```powershell
.\.venv\Scripts\python.exe src/first_request.py
```
