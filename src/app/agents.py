from typing import List, Dict, Any
import time


class AgentBase:
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError()


class RequirementUnderstandingAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        req = payload.get("requirement", "")
        # naive extraction
        return {"intent": req, "ambiguities": []}


class TaskDecomposerAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        intent = payload.get("intent", "")
        # produce a fixed decomposition for URL shortener
        tasks = [
            {"id": "design", "name": "Design architecture"},
            {"id": "code", "name": "Generate code"},
            {"id": "tests", "name": "Generate tests"},
            {"id": "validate", "name": "Run validation"},
            {"id": "docs", "name": "Generate docs"},
        ]
        deps = {"code": ["design"], "tests": ["code"], "validate": ["tests"], "docs": ["code"]}
        return {"tasks": tasks, "deps": deps}


class CodeGenAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        # In a real system this would synthesize code. Here we note produced artifact.
        time.sleep(0.2)
        return {"artifact": "shortener_service", "path": "src/app/shortener.py"}


class TestGenAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        time.sleep(0.1)
        return {"artifact": "tests", "path": "src/app/tests"}


class ValidatorAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        # Run simple static checks (simulated)
        return {"status": "ok", "details": "All checks passed"}


class DocumentationAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {"artifact": "docs", "path": "architecture.md"}
