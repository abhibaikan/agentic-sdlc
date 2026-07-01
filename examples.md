**Example Scenarios**

## 1) Greenfield — URL shortener

Requirement:

> Build a scalable URL shortener service with APIs, persistence, and analytics.

Workflow:

- RequirementUnderstandingAgent normalizes this into a software engineering objective.
- TaskDecomposerAgent creates a task graph for design, code generation, tests, validation, and documentation.
- CodeGenAgent synthesizes the FastAPI service, persistence model, and analytics API.
- TestGenAgent produces a validation harness for create/resolve/analytics flows.
- ValidatorAgent verifies that outputs are syntactically valid and that service behavior is testable.

Generated artifacts:

- `src/app/shortener.py`
- `src/app/models.py`
- `src/app/main.py`
- `src/app/tests/test_shortener.py`
- `architecture.md`
- `README.md`

Sample orchestrator trace:

```json
{
  "status": "success",
  "trace": [
    {"step": "understand", "out": {"intent": "Build a scalable URL shortener service with APIs, persistence, and analytics.", "ambiguities": []}},
    {"step": "decompose", "out": {"tasks": [...], "deps": {...}}},
    {"step": "codegen", "out": {"artifact": "shortener_service", "path": "src/app/shortener.py"}},
    {"step": "testgen", "out": {"artifact": "tests", "path": "src/app/tests"}},
    {"step": "validate", "out": {"status": "ok", "details": "All checks passed"}},
    {"step": "docs", "out": {"artifact": "docs", "path": "architecture.md"}}
  ]
}
```

## 2) Brownfield — Refactor existing URL module (simulated)

Requirement:

> Enhance the existing URL service to include click analytics and make the storage layer more robust.

Workflow:

- RequirementUnderstandingAgent maps the request to existing service improvements.
- TaskDecomposerAgent identifies impacted modules, including service code, persistence, and tests.
- The system simulates a brownfield analysis by producing a targeted change plan rather than full greenfield generation.
- Validation confirms that the refactor plan remains consistent with the current architecture and does not break the API contract.

Example outcome:

- Impacted service: `src/app/shortener.py`
- Added analytics endpoint: `GET /analytics/{code}`
- Preserved behavior: `POST /shorten` and redirect semantics
- Generated regression tests for hit counting

## 3) Ambiguous requirement — "Improve URL analytics"

Requirement:

> Improve URL analytics.

Workflow:

- RequirementUnderstandingAgent recognizes the ambiguity and marks the need for clarification.
- In a controlled autonomy model, the system would ask for scope: count, dashboards, attribution, or latency.
- For this prototype, the agent proceeds conservatively with a focused plan: add click counts and an analytics API.
- TaskDecomposerAgent produces a minimal set of tasks aligned with the clarified intent.

Conservative enhancement:

- Add per-link hit tracking in `src/app/models.py`
- Add `GET /analytics/{code}` in `src/app/main.py`
- Add regression tests covering analytics accuracy

This example shows how the prototype handles partial ambiguity by surfacing questions, then continuing with a safe, reviewable output.

---

Each scenario demonstrates:

- task decomposition
- multi-step orchestration
- artifact generation
- validation and risk-aware execution
