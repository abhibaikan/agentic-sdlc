from typing import Dict, Any
import traceback

try:
    from .agents import (
        RequirementUnderstandingAgent,
        TaskDecomposerAgent,
        CodeGenAgent,
        TestGenAgent,
        ValidatorAgent,
        DocumentationAgent,
    )
    _AGENTS_AVAILABLE = True
except Exception as _e:
    # If agents (and their LLM/langgraph deps) are missing, defer failure to runtime
    _AGENTS_AVAILABLE = False
    _AGENTS_IMPORT_ERROR = _e


class Orchestrator:
    def __init__(self, auto_approve: bool = True):
        self.auto_approve = auto_approve
        if _AGENTS_AVAILABLE:
            self.req_agent = RequirementUnderstandingAgent()
            self.decompose_agent = TaskDecomposerAgent()
            self.codegen_agent = CodeGenAgent()
            self.test_agent = TestGenAgent()
            self.validator_agent = ValidatorAgent()
            self.doc_agent = DocumentationAgent()

    def run(self, requirement: str) -> Dict[str, Any]:
        if not _AGENTS_AVAILABLE:
            return {
                "status": "error",
                "error": "Required agent dependencies not available. Ensure 'langchain', 'openai', and 'langgraph' are installed and configured.",
                "detail": str(_AGENTS_IMPORT_ERROR),
            }

        context: Dict[str, Any] = {"requirement": requirement}
        trace = []
        artifacts = []
        try:
            # 1. Understand requirement
            r = self.req_agent.run(context)
            trace.append({"step": "understand", "out": r})

            # 2. Decompose into tasks
            d = self.decompose_agent.run(r)
            trace.append({"step": "decompose", "out": d})

            # 3. Execute tasks honoring dependencies
            tasks = {t["id"]: t for t in d.get("tasks", [])}
            deps = d.get("deps", {})

            completed = set()
            failed = []

            def can_run(task_id: str) -> bool:
                for dep in deps.get(task_id, []):
                    if dep not in completed:
                        return False
                return True

            # naive loop to run tasks until all are processed or stuck
            pending = list(tasks.keys())
            while pending:
                progressed = False
                for tid in pending[:]:
                    if not can_run(tid):
                        continue
                    progressed = True
                    pending.remove(tid)
                    task = tasks[tid]
                    try:
                        if tid == "discover":
                            out = {"found": ["src/app/shortener.py"], "requirement": requirement}
                        elif tid == "impact":
                            out = {"impacted": ["shortener_service"], "tests": ["test_shortener.py"]}
                        elif tid == "design":
                            out = {"design": "minimal", "notes": "keep existing API"}
                        elif tid == "code":
                            code_out = self.codegen_agent.run({"artifact_name": "shortener_service", "requirement": requirement})
                            artifacts.append(code_out)
                            out = code_out
                        elif tid == "tests":
                            test_out = self.test_agent.run({"based_on": artifacts})
                            artifacts.append(test_out)
                            out = test_out
                        elif tid == "validate":
                            val_out = self.validator_agent.run({"artifacts": artifacts})
                            out = val_out
                        elif tid == "docs":
                            docs_out = self.doc_agent.run({"requirement": requirement, "artifacts": artifacts})
                            artifacts.append(docs_out)
                            out = docs_out
                        else:
                            out = {"status": "skipped", "task": tid}
                        trace.append({"step": tid, "out": out})
                        completed.add(tid)
                    except Exception as e:
                        failed.append({"task": tid, "error": str(e)})
                        trace.append({"step": tid, "out": {"error": str(e)}})
                        # attempt recovery: mark failed and continue
                        completed.add(tid)

                if not progressed:
                    # circular dependency or missing deps
                    break

            result = {"status": "success" if not failed else "partial", "trace": trace, "artifacts": artifacts, "failures": failed}
            return result
        except Exception as e:
            return {"status": "error", "error": str(e), "trace": trace, "traceback": traceback.format_exc()}
