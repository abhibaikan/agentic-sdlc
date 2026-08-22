from typing import List, Dict, Any
import time
import os
import json
import datetime


class AgentBase:
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError()


class RequirementUnderstandingAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        req = payload.get("requirement", "")
        lower = req.lower()
        scope = "greenfield"
        targets = []
        ambiguities = []
        if "shorten" in lower or "url" in lower or "redirect" in lower:
            scope = "brownfield"
            targets.append("shortener")
        if "add" in lower or "create" in lower or "new" in lower:
            scope = "greenfield" if scope != "brownfield" else scope
        if "how" in lower or "should" in lower or "?" in req:
            ambiguities.append("clarify acceptance criteria")

        return {"intent": req, "scope": scope, "targets": targets, "ambiguities": ambiguities}


class TaskDecomposerAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        intent = payload.get("intent", "")
        scope = payload.get("scope", "greenfield")

        # Build a structured task list depending on scope
        tasks = []
        deps = {}

        # common discovery task
        tasks.append({"id": "discover", "name": "Discover impacted modules and APIs"})

        if scope == "brownfield":
            tasks.append({"id": "impact", "name": "Analyze impact and tests to run"})
            deps["impact"] = ["discover"]
            tasks.append({"id": "design", "name": "Design minimal change to satisfy requirement"})
            deps["design"] = ["impact"]
            tasks.append({"id": "code", "name": "Generate or modify code"})
            deps["code"] = ["design"]
        else:
            tasks.append({"id": "design", "name": "Design new component"})
            deps["design"] = ["discover"]
            tasks.append({"id": "code", "name": "Generate code for new component"})
            deps["code"] = ["design"]

        tasks.append({"id": "tests", "name": "Generate tests and test harness"})
        deps["tests"] = ["code"]

        tasks.append({"id": "validate", "name": "Run validation and static checks"})
        deps["validate"] = ["tests"]

        tasks.append({"id": "docs", "name": "Generate documentation and summary"})
        deps["docs"] = ["code"]

        return {"tasks": tasks, "deps": deps}


class CodeGenAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        # Simulate code generation by writing a small stub file into generated/
        base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        gen_dir = os.path.join(base, "generated")
        os.makedirs(gen_dir, exist_ok=True)
        name = payload.get("artifact_name", "artifact")
        ts = datetime.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        fname = f"{ts}_{name}.py"
        path = os.path.join(gen_dir, fname)
        content = f"# Generated artifact: {name}\n# Based on requirement: {payload.get('requirement', '')}\n\n"
        content += "def generated_entry():\n    return 'ok'\n"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content)
        time.sleep(0.1)
        return {"artifact": name, "path": os.path.relpath(path, base)}


class TestGenAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        gen_dir = os.path.join(base, "generated")
        os.makedirs(gen_dir, exist_ok=True)
        ts = datetime.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        fname = f"{ts}_test_generated.py"
        path = os.path.join(gen_dir, fname)
        content = "# Generated tests\ndef test_generated_dummy():\n    assert True\n"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content)
        time.sleep(0.05)
        return {"artifact": "generated_tests", "path": os.path.relpath(path, base)}


class ValidatorAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        # Perform conservative validation: ensure artifacts exist and basic checks
        base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        artifacts = payload.get("artifacts", [])
        results = []
        risks = []
        for a in artifacts:
            p = os.path.join(base, a.get("path", ""))
            exists = os.path.exists(p)
            results.append({"artifact": a.get("artifact"), "path": a.get("path"), "exists": exists})
            if not exists:
                risks.append(f"Missing artifact: {a.get('path')}")

        status = "ok" if all(r.get("exists") for r in results) else "fail"
        return {"status": status, "results": results, "risks": risks}


class DocumentationAgent(AgentBase):
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        path = os.path.join(base, "generated_docs.md")
        lines = []
        lines.append("# Generated Documentation\n")
        lines.append(f"Requirement: {payload.get('requirement', '')}\n")
        artifacts = payload.get("artifacts", [])
        if artifacts:
            lines.append("## Artifacts\n")
            for a in artifacts:
                lines.append(f"- {a.get('artifact')}: {a.get('path')}\n")
        with open(path, "w", encoding="utf-8") as fh:
            fh.writelines(lines)
        return {"artifact": "docs", "path": os.path.relpath(path, base)}
