# Agentic SDLC Prototype — URL Shortener Use Case

This prototype demonstrates an agentic system that transforms a requirement into a reviewable engineering outcome.

Quick start (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn src.app.main:app --reload --port 8000
```

Endpoints:
- `POST /orchestrate` — run the orchestrator against a requirement JSON
- `POST /shorten` — create short URL
- `GET /{code}` — redirect to original URL
- `GET /analytics/{code}` — retrieve hit count

See [architecture.md](architecture.md) and [examples.md](examples.md).
