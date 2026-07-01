**Example Scenarios**

1) Greenfield — URL shortener
- Orchestrator decomposes requirement, designs architecture, generates `src/app/shortener.py`, `models`, tests, and docs.

2) Brownfield — Refactor existing URL module (simulated)
- System analyzes changed files, identifies impacted modules, proposes targeted refactors, runs tests.

3) Ambiguous requirement — "Improve URL analytics"
- Agent asks clarifying questions (simulated), then proceeds with a conservative plan: add hit counts and basic reporting.

Each example demonstrates task decomposition, dependency sequencing, artifact generation, and validation.
