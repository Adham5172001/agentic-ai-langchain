# Agent Workflow Prototype

An offline demonstration of task routing between a mock research agent and a restricted Python execution agent.

## What is implemented

- Rule-based orchestration
- Built-in mock research knowledge base
- Restricted local Python execution
- Multi-step research pipeline state
- No external API or model calls

## Run

```bash
pip install numpy pandas
python run_agent.py
```

The demo is deterministic and educational. It does not use LangChain, LangGraph, Tavily, or an LLM at runtime.

## Structure

- `agents/orchestrator.py` — task routing
- `agents/research_agent.py` — mock research
- `agents/code_agent.py` — restricted execution
- `workflows/research_pipeline.py` — multi-step state flow

## Validation

`python run_agent.py`

## License

[MIT](LICENSE)
