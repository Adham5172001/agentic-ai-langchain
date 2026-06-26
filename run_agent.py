"""
Agentic AI Demo — Multi-Agent System
Author: Adham Aboulkheir
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from agents.orchestrator import OrchestratorAgent
from workflows.research_pipeline import ResearchPipeline


def main():
    print("=" * 60)
    print("AGENTIC AI WITH LANGCHAIN & LANGGRAPH DEMO")
    print("Author: Adham Aboulkheir")
    print("=" * 60)
    
    print("\n[Mode 1] Orchestrator Agent")
    print("-" * 40)
    orchestrator = OrchestratorAgent()
    
    tasks = [
        "Research the latest developments in biological neural computing",
        "Compute statistics for a sample dataset",
        "Find information about fuzzy logic applications in AI",
    ]
    
    for task in tasks:
        state = orchestrator.run(task, verbose=True)
        print(f"  Result: {state.final_answer[:120]}...")
        print()
    
    print("\n[Mode 2] Research Pipeline")
    print("-" * 40)
    pipeline = ResearchPipeline()
    state = pipeline.run(
        "Research neural biocomputers and compute sample statistics",
        verbose=True
    )
    print(f"  Final: {state.final_answer[:150]}...")
    print(f"  Steps: {state.iteration}")
    
    print("\n✓ Demo complete!")


if __name__ == "__main__":
    main()
