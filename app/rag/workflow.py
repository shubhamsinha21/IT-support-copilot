import logging
from typing import Literal
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langgraph.graph import StateGraph, START, END
from app.core.config import get_settings
from app.rag.state import AgentState, RouteDecision, EvidenceGrade
from app.rag.vectorstore import get_retriever

logger = logging.getLogger(__name__)
settings = get_settings()

_llm = None
_web_search = None

# Initialize the LLM instance only once

from langchain_groq import ChatGroq

# Initialize the LLM instance only once
def llm():
    global _llm

    if _llm is None:
        # Check whether the Groq API key is configured
        if not settings.groq_api_key:
            raise RuntimeError("GROQ_API_KEY is missing")

        # Initialize Groq LLM with deterministic responses
        _llm = ChatGroq(
            model=settings.groq_model,
            temperature=0,
            api_key=settings.groq_api_key,
        )

    return _llm

# # Initialize the Tavily web search

def web_search_tool():
    global _web_search
    if _web_search is None:
        if not settings.tavily_api_key:
            raise RuntimeError("TAVILY_API_KEY is missing")
        _web_search = TavilySearch(
            tavily_api_key=settings.tavily_api_key,
            max_results=5,
            topic="general",
            include_answer=True,
            include_raw_content=False,
        )
    return _web_search

# Logic for tracing execution state

def add_trace(state: AgentState, message: str):
    return [*state.get("trace", []), message]

