from typing import Dict, Any
from .agents import (
    RequirementUnderstandingAgent,
    TaskDecomposerAgent,
    CodeGenAgent,
    TestGenAgent,
    ValidatorAgent,
    DocumentationAgent,
)
import traceback


class Orchestrator:
    def __init__(self, auto_approve: bool = True):
        self.req_agent = RequirementUnderstandingAgent()
        self.decompose_agent = TaskDecomposerAgent()
        self.codegen_agent = CodeGenAgent()
        self.test_agent = TestGenAgent()
        self.validator_agent = ValidatorAgent()
        self.doc_agent = DocumentationAgent()
        self.auto_approve = auto_approve

    def run(self, requirement: str) -> Dict[str, Any]:
        context: Dict[str, Any] = {"requirement": requirement}
        trace = []
        try:
            r = self.req_agent.run(context)
            trace.append({"step": "understand", "out": r})

            d = self.decompose_agent.run(r)
            trace.append({"step": "decompose", "out": d})

            # design (implicit in decompose)
            code_out = self.codegen_agent.run(d)
            trace.append({"step": "codegen", "out": code_out})

            tests_out = self.test_agent.run(code_out)
            trace.append({"step": "testgen", "out": tests_out})

            val_out = self.validator_agent.run(tests_out)
            trace.append({"step": "validate", "out": val_out})

            docs_out = self.doc_agent.run(val_out)
            trace.append({"step": "docs", "out": docs_out})

            return {"status": "success", "trace": trace}
        except Exception as e:
            return {"status": "error", "error": str(e), "trace": trace, "traceback": traceback.format_exc()}
