"""
Research Pipeline — LangGraph-style Workflow
Author: Adham Aboulkheir
"""
from dataclasses import dataclass, field
from typing import Optional, List
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from agents.research_agent import ResearchAgent
from agents.code_agent import CodeAgent


@dataclass
class PipelineState:
    task: str
    messages: List[dict] = field(default_factory=list)
    research_results: Optional[object] = None
    code_results: Optional[object] = None
    final_answer: Optional[str] = None
    iteration: int = 0
    max_iterations: int = 5
    
    def add_message(self, role: str, content: str):
        self.messages.append({"role": role, "content": content})
    
    def is_complete(self) -> bool:
        return self.final_answer is not None or self.iteration >= self.max_iterations


class ResearchPipeline:
    """
    Multi-step research pipeline combining research and code agents.
    Implements a simple LangGraph-style state machine.
    """
    
    def __init__(self):
        self.research_agent = ResearchAgent()
        self.code_agent = CodeAgent()
    
    def _route(self, state: PipelineState) -> str:
        """Determine next step based on task and state."""
        task_lower = state.task.lower()
        
        if state.iteration == 0:
            if any(kw in task_lower for kw in ["research", "find", "what", "explain", "overview"]):
                return "research"
            elif any(kw in task_lower for kw in ["compute", "calculate", "analyse", "code"]):
                return "code"
            return "research"
        elif state.iteration == 1 and state.research_results:
            if any(kw in task_lower for kw in ["compute", "calculate", "statistics"]):
                return "code"
        
        return "finalize"
    
    def run(self, task: str, verbose: bool = True) -> PipelineState:
        """Execute the research pipeline."""
        state = PipelineState(task=task)
        state.add_message("user", task)
        
        if verbose:
            print(f"\n[Pipeline] Task: {task}")
        
        while not state.is_complete():
            next_step = self._route(state)
            
            if next_step == "research":
                if verbose:
                    print(f"  [Step {state.iteration+1}] Research Agent")
                state.research_results = self.research_agent.research(task)
                state.add_message("research_agent", state.research_results.summary)
                
            elif next_step == "code":
                if verbose:
                    print(f"  [Step {state.iteration+1}] Code Agent")
                state.code_results = self.code_agent.generate_and_run(task)
                output = state.code_results.stdout if state.code_results.success else state.code_results.stderr
                state.add_message("code_agent", output[:200])
                
            elif next_step == "finalize":
                parts = []
                if state.research_results:
                    parts.append(f"Research: {state.research_results.summary[:150]}")
                if state.code_results and state.code_results.success:
                    parts.append(f"Code output: {state.code_results.stdout[:100]}")
                state.final_answer = " | ".join(parts) if parts else "Task completed."
                
                if verbose:
                    print(f"  [Finalized] Answer ready")
            
            state.iteration += 1
        
        return state


if __name__ == "__main__":
    print("Research Pipeline Demo")
    pipeline = ResearchPipeline()
    
    tasks = [
        "Research neural biocomputer technology and its applications",
        "Analyse a dataset and compute basic statistics",
    ]
    
    for task in tasks:
        state = pipeline.run(task, verbose=True)
        print(f"\nFinal Answer: {state.final_answer[:200]}")
        print(f"Completed in {state.iteration} steps")
        print("=" * 60)
