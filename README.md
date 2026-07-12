# Agent Workflow Prototype

> **Maturity: offline prototype.** The current code uses rule-based routing, a mock search knowledge base, and a restricted local execution demo. It does not call an LLM, Tavily, LangChain, or LangGraph at runtime, and it should not be treated as an autonomous production agent system.

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://python.org)
[![LangChain](https://img.shields.io/badge/LangChain-0.2+-green)](https://langchain.com)
[![LangGraph](https://img.shields.io/badge/LangGraph-0.1+-blue)](https://langchain-ai.github.io/langgraph/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

A multi-agent AI workflow system built with LangChain and LangGraph that enables autonomous, multi-step task execution. Agents can use tools, call APIs, write and execute code, and collaborate with each other to complete complex tasks.

## Architecture

```
User Request
      │
  Orchestrator Agent (GPT-4)
  ├── Task decomposition
  ├── Agent routing
  └── Result synthesis
        │
  ┌─────────────────────────────────────┐
  │           Specialist Agents          │
  │  ┌──────────┐  ┌──────────────────┐ │
  │  │ Research │  │  Code Execution  │ │
  │  │  Agent   │  │      Agent       │ │
  │  └──────────┘  └──────────────────┘ │
  │  ┌──────────┐  ┌──────────────────┐ │
  │  │   Data   │  │   API Calling    │ │
  │  │  Agent   │  │      Agent       │ │
  │  └──────────┘  └──────────────────┘ │
  └─────────────────────────────────────┘
        │
  Tool Layer
  ├── Web search (Tavily)
  ├── Python REPL
  ├── File system
  ├── REST API calls
  └── Database queries
```

## Features

- **LangGraph state machine**: Defines agent workflows as directed graphs with conditional routing
- **Tool use**: Agents can search the web, execute Python, call APIs, and read/write files
- **Memory**: Persistent conversation memory with vector store retrieval
- **Human-in-the-loop**: Optional checkpoints for human approval of sensitive actions
- **Streaming**: Real-time streaming of agent thoughts and actions

## Example Workflows

### Research & Analysis Pipeline
```python
from workflows import ResearchPipeline

pipeline = ResearchPipeline()
result = await pipeline.run(
    "Analyse the latest trends in biological neural computing 
     and summarise the top 5 papers from 2024-2025"
)
```

### Data Analysis Agent
```python
from agents import DataAnalysisAgent

agent = DataAnalysisAgent(tools=["python_repl", "file_system"])
result = await agent.run(
    "Load the CSV file, clean missing values, 
     run a correlation analysis, and generate a heatmap"
)
```

## Installation

```bash
git clone https://github.com/Adham5172001/agentic-ai-langchain.git
cd agentic-ai-langchain
pip install -r requirements.txt
cp .env.example .env
# Add API keys to .env

python examples/research_agent.py
```

## Project Structure

```
agentic-ai-langchain/
├── agents/
│   ├── orchestrator.py      # Main orchestrator agent
│   ├── research_agent.py    # Web research specialist
│   ├── code_agent.py        # Code execution specialist
│   └── data_agent.py        # Data analysis specialist
├── workflows/
│   ├── research_pipeline.py # LangGraph research workflow
│   └── analysis_pipeline.py # LangGraph analysis workflow
├── tools/
│   ├── web_search.py
│   ├── python_repl.py
│   └── file_tools.py
├── memory/
│   └── vector_store.py
├── examples/
│   ├── research_agent.py
│   └── data_analysis.py
├── requirements.txt
└── README.md
```

## License

MIT License
