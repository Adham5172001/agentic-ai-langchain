"""Rule-based orchestrator for the offline agent workflow demo."""
from dataclasses import dataclass

from agents.code_agent import CodeAgent
from agents.research_agent import ResearchAgent


@dataclass
class OrchestratorState:
    task: str
    route: str
    final_answer: str


class OrchestratorAgent:
    """Route a task to one of the repository's local demonstration agents."""

    def __init__(self):
        self.research_agent = ResearchAgent()
        self.code_agent = CodeAgent()

    def run(self, task: str, verbose: bool = False) -> OrchestratorState:
        task_lower = task.lower()
        code_task = any(word in task_lower for word in ("compute", "calculate", "statistics", "code"))
        route = "code" if code_task else "research"

        if verbose:
            print(f"  [Orchestrator] route={route}")

        if route == "code":
            result = self.code_agent.generate_and_run(task)
            answer = result.stdout.strip() if result.success else result.stderr.strip()
        else:
            report = self.research_agent.research(task)
            answer = report.summary

        return OrchestratorState(task=task, route=route, final_answer=answer or "Task completed.")

