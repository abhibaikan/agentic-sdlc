**Architecture Overview**

This prototype contains:

- `agents` — lightweight agent classes that perform distinct responsibilities: requirement understanding, task decomposition, codegen, testing, validation, and documentation.
- `orchestrator` — coordinates agents, manages dependencies, executes multi-step workflows with basic error handling and controlled approvals.
- `shortener` — produced engineering artifact: a FastAPI URL shortener with SQLite persistence and simple analytics.
- `tests` — unit/integration tests demonstrating validation.

Execution model:

- The orchestrator accepts a requirement and constructs a directed sequence of tasks.
- Agents run (simulated autonomous execution) and return artifacts.
- Human approval can be required between critical steps (configurable).

Design decisions:

- Use FastAPI and SQLModel for rapid, production-like prototypes.
- Keep agents lightweight and deterministic to make outputs reviewable.
- Provide explicit validation and recovery paths when a step fails.
