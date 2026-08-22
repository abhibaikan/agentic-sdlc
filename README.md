# Agentic SDLC Prototype

This repository contains a small prototype demonstrating an agentic SDLC workflow that transforms a natural-language requirement into reviewable engineering outputs.

Contents
- `src/app`: application code (FastAPI service and agents)
- `src/app/orchestrator.py`: orchestration engine coordinating agents
- `src/app/agents.py`: modular agents (requirement understanding, decomposition, codegen, testgen, validator, docs)
- `src/app/shortener.py`: example service (URL shortener)
- `generated/`: artifacts produced by agents at runtime

Requirements
- Python 3.10+
- Git (optional)

Quick setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Quick setup (macOS / Linux)

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run tests

```bash
pytest -q
```

Run the API locally

```bash
uvicorn src.app.main:app --reload --host 127.0.0.1 --port 8000
```

Endpoints
- POST `/orchestrate`: Accepts JSON `{ "requirement": "<text>" }` and runs the Orchestrator to produce artifacts and a trace. Example:

```bash
curl -s -X POST http://127.0.0.1:8000/orchestrate -H 'Content-Type: application/json' -d '{"requirement":"Add a URL shorten/redirect feature"}' | jq
```

- POST `/shorten`: Create a shortened URL (example service provided).
- GET `/{code}`: Redirect to target URL.
- GET `/analytics/{code}`: Get analytics for a shortened code.

Generated artifacts
- Artifacts created by agents are saved to the `generated/` directory at repository root. Documentation summary is written to `generated_docs.md`.

Design notes (short)
- Requirement Understanding: `RequirementUnderstandingAgent` normalizes intent, scope (greenfield/brownfield), targets, and flags ambiguities.
- Task Decomposition: `TaskDecomposerAgent` produces a DAG of tasks and dependencies.
- Workflow Orchestration: `Orchestrator` executes tasks honoring dependencies, collects artifacts, and captures trace and failures.
- Agents: `CodeGenAgent` and `TestGenAgent` synthesize basic files into `generated/`; `ValidatorAgent` conservatively checks artifact existence; `DocumentationAgent` generates a short summary.

Validation & risk controls
- Core validation is provided via unit tests (`pytest`) and `ValidatorAgent` checks.
- The orchestration collects `risks` for missing artifacts and reports partial failures in the response.
- Controlled autonomy: `Orchestrator` runs deterministically; human oversight is available by toggling the `auto_approve` flag when constructing `Orchestrator` in `src/app/main.py`.

Limitations & assumptions
- This is a prototype: code generation is a stub that writes simple Python files under `generated/`.
- No external LLMs are called — the agents are rule-based to demonstrate orchestration patterns.
- Not safe for unreviewed production changes; all generated artifacts should be code-reviewed before merge.

Next steps (suggested)
- Expand `CodeGenAgent` to generate meaningful code (templates or LLM integration).
- Add an approval workflow / UI for human review of artifacts.
- Add integration tests exercising the full `POST /orchestrate` flow and verifying artifacts.

If you want, I can (a) expand generated artifact content and add integration tests, (b) add an HTTP endpoint to preview orchestration artifacts, or (c) produce a final engineering summary document with implementation rationale — tell me which to pick next.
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
