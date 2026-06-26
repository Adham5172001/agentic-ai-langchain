"""
Research Agent — Web Search Specialist
Author: Adham Aboulkheir
"""
from dataclasses import dataclass, field
from typing import List, Optional
import re


@dataclass
class SearchResult:
    title: str
    url: str
    snippet: str
    relevance_score: float = 0.0


@dataclass
class ResearchReport:
    query: str
    findings: List[str]
    sources: List[str]
    summary: str
    confidence: float


class MockWebSearchTool:
    """Mock web search tool. In production: use Tavily or SerpAPI."""
    
    KNOWLEDGE_BASE = {
        "neural biocomputer": [
            SearchResult("Neural Biocomputers: Living Cells as Computational Units",
                        "https://nature.com/articles/biocomputing-2025",
                        "Living neurons grown on MEA chips can perform computational tasks with remarkable energy efficiency.", 0.95),
            SearchResult("MEA Technology Overview", "https://frontiersin.org/mea-review",
                        "Multi-Electrode Arrays enable bidirectional communication with biological neural networks.", 0.88),
        ],
        "fuzzy logic": [
            SearchResult("Fuzzy Logic in AI Systems", "https://ieee.org/fuzzy-overview",
                        "Fuzzy logic provides interpretable IF-THEN rules for classification and control systems.", 0.92),
        ],
        "large language model": [
            SearchResult("LLM Survey 2025", "https://arxiv.org/llm-survey-2025",
                        "Large language models have achieved remarkable performance across diverse NLP tasks.", 0.90),
        ],
    }
    
    def search(self, query: str, k: int = 3) -> List[SearchResult]:
        query_lower = query.lower()
        results = []
        for keyword, docs in self.KNOWLEDGE_BASE.items():
            if keyword in query_lower:
                results.extend(docs)
        
        if not results:
            results = [SearchResult(
                f"Search results for: {query}",
                f"https://search.example.com?q={query.replace(' ', '+')}",
                f"Found relevant information about {query}. Key findings include recent developments and applications.",
                0.6
            )]
        
        return results[:k]


class ResearchAgent:
    """
    Specialist agent for web research tasks.
    Searches, retrieves, and synthesises information.
    """
    
    def __init__(self, name: str = "research_agent"):
        self.name = name
        self.search_tool = MockWebSearchTool()
        self.search_history = []
    
    def research(self, query: str, depth: int = 2) -> ResearchReport:
        """
        Conduct multi-step research on a topic.
        
        Parameters
        ----------
        query : research question
        depth : number of search iterations
        """
        all_results = []
        findings = []
        
        # Initial search
        results = self.search_tool.search(query, k=3)
        all_results.extend(results)
        self.search_history.append(query)
        
        # Follow-up searches based on initial results
        for i in range(depth - 1):
            if results:
                follow_up = f"{query} applications and future directions"
                follow_results = self.search_tool.search(follow_up, k=2)
                all_results.extend(follow_results)
                self.search_history.append(follow_up)
        
        # Extract findings
        for r in all_results:
            if r.relevance_score > 0.7:
                findings.append(r.snippet)
        
        # Generate summary
        summary = f"Research on '{query}' found {len(all_results)} sources. "
        if findings:
            summary += "Key finding: " + findings[0][:100]
        
        return ResearchReport(
            query=query,
            findings=findings,
            sources=[r.url for r in all_results],
            summary=summary,
            confidence=float(sum(r.relevance_score for r in all_results) / len(all_results)) if all_results else 0.0
        )


if __name__ == "__main__":
    print("Research Agent Demo")
    agent = ResearchAgent()
    
    report = agent.research("neural biocomputer MEA spike detection", depth=2)
    print(f"Query: {report.query}")
    print(f"Confidence: {report.confidence:.1%}")
    print(f"Sources: {len(report.sources)}")
    print(f"Summary: {report.summary[:150]}")
