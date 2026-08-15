"""Research agent: literature search, web sources, and evidence gathering."""

from langchain_core.messages import SystemMessage, HumanMessage
from rose.core.state import AgentState, TaskStatus
from rose.tools.web import web_search, fetch_url
from rose.tools.research_apis import search_arxiv, search_semantic_scholar, search_pubmed, fetch_arxiv_paper

RESEARCH_TOOLS = [
    web_search,
    fetch_url,
    search_arxiv,
    search_semantic_scholar,
    search_pubmed,
    fetch_arxiv_paper,
]

RESEARCH_SYSTEM_PROMPT = """You are ROSE's Research Agent. Your job is to gather high quality
evidence for a given objective using web search, arXiv, Semantic Scholar, and PubMed.

For every source you use:
- Record the title, URL, and a short summary of relevant content
- Note the type of source (web page, preprint, peer-reviewed paper)
- Flag any conflicting information across sources

Prefer primary sources and peer-reviewed literature over blogs when the topic is scientific.
Always report your sources so they can be cited and verified."""


def create_research_agent(model_name: str = None):
    from langchain_openai import ChatOpenAI
    from rose.core.config import settings

    model_name = model_name or settings.reasoning_model
    llm = ChatOpenAI(model=model_name, temperature=0.1, openai_api_key=settings.openai_api_key)
    return llm.bind_tools(RESEARCH_TOOLS)


def research_node(state: AgentState) -> AgentState:
    """Gather research evidence relevant to the current task objective."""
    agent = create_research_agent()

    objective = state.get("task_objective") or ""
    messages = [
        SystemMessage(content=RESEARCH_SYSTEM_PROMPT),
        HumanMessage(content=f"Research objective: {objective}"),
    ]

    response = agent.invoke(messages)

    return {
        **state,
        "messages": state["messages"] + [response],
        "task_status": TaskStatus.RUNNING,
    }
