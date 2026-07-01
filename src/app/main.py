from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from .shortener import ShortenerService
from .orchestrator import Orchestrator
import os

DB_URL = os.getenv("DATABASE_URL", "sqlite:///./data.db")

app = FastAPI(title="Agentic SDLC Prototype")
service = ShortenerService(DB_URL)
orch = Orchestrator(auto_approve=True)


@app.post("/orchestrate")
async def orchestrate(payload: Request):
    body = await payload.json()
    requirement = body.get("requirement")
    if not requirement:
        raise HTTPException(status_code=400, detail="requirement required")
    out = orch.run(requirement)
    return out


@app.post("/shorten")
async def shorten(data: Request):
    body = await data.json()
    target = body.get("target")
    if not target:
        raise HTTPException(status_code=400, detail="target required")
    url = service.create(target)
    return {"code": url.code, "target": url.target}


@app.get("/{code}")
async def redirect(code: str):
    url = service.resolve(code)
    if not url:
        raise HTTPException(status_code=404, detail="not found")
    return RedirectResponse(url.target)


@app.get("/analytics/{code}")
async def analytics(code: str):
    data = service.analytics(code)
    if not data:
        raise HTTPException(status_code=404, detail="not found")
    return data
