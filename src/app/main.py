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
        """Run the agentic Orchestrator on a natural-language requirement.

        Request body (application/json):
            {
                "requirement": "<natural language requirement describing desired feature or change>"
            }

        Response (application/json):
            - status: "success" | "partial" | "error"
            - trace: list of steps executed by the orchestrator. Each step is an object
                             with keys: "step" (name) and "out" (agent output).
            - artifacts: list of produced artifacts with {"artifact": name, "path": relative_path}
            - failures: list of any task failures encountered

        Errors:
            - 400 if the request body is missing or malformed

        Example:
            POST /orchestrate
            {"requirement":"Add a URL shorten/redirect feature"}
        """
        body = await payload.json()
        requirement = body.get("requirement")
        if not requirement:
                raise HTTPException(status_code=400, detail="requirement required")
        out = orch.run(requirement)
        return out


@app.post("/shorten")
async def shorten(data: Request):
        """Create a shortened URL using the example ShortenerService.

        Request body (application/json):
            { "target": "https://example.com/path" }

        Response (application/json):
            { "code": "abc123", "target": "https://example.com/path" }

        Errors:
            - 400 if `target` is missing from the request body
        """
        body = await data.json()
        target = body.get("target")
        if not target:
                raise HTTPException(status_code=400, detail="target required")
        url = service.create(target)
        return {"code": url.code, "target": url.target}


@app.get("/{code}")
async def redirect(code: str):
        """Redirect to the target URL for a given short code.

        Path parameter:
            - code: the shortened code string

        Responses:
            - 307 Redirect to the original `target` URL when found
            - 404 JSON error when the code is not found
        """
        url = service.resolve(code)
        if not url:
                raise HTTPException(status_code=404, detail="not found")
        return RedirectResponse(url.target)


@app.get("/analytics/{code}")
async def analytics(code: str):
        """Return analytics for a shortened code.

        Path parameter:
            - code: the shortened code string

        Response (application/json):
            { "code": "abc123", "target": "https://...", "hits": 42 }

        Errors:
            - 404 if the code is not found
        """
        data = service.analytics(code)
        if not data:
                raise HTTPException(status_code=404, detail="not found")
        return data
