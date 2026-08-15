"""Executive agent: ROSE's top-level planner and delegator.

The executive agent receives the user's objective, plans subtasks, and
either answers directly or delegates to specialist agents / tools.
"""

from langchain_core.messages import SystemMessage
from rose.core.persona import ROSE_SYSTEM_PROMPT
from rose.core.state import AgentState, TaskStatus
from rose.tools.web import web_search, fetch_url
from rose.tools.filesystem import read_file, write_file, list_directory
from rose.tools.python_sandbox import run_python_code
from rose.tools.research_apis import search_arxiv, search_semantic_scholar


EXECUTIVE_TOOLS = [
    web_search,
    fetch_url,
    read_file,
    write_file,
    list_directory,
    run_python_code,
    search_arxiv,
    search_semantic_scholar,
]


def create_executive_agent(model_name: str = None):
    """Build the executive agent's LLM, bound to its tool set.

    Imports langchain_openai and settings lazily so that simply importing
    this module (e.g. for EXECUTIVE_TOOLS) never requires an OpenAI API key
    or network access, which keeps unit tests fast and offline-friendly.
    """
    from langchain_openai import ChatOpenAI
    from rose.core.config import settings

    model_name = model_name or settings.reasoning_model
    llm = ChatOpenAI(
        model=model_name,
        temperature=0.1,
        openai_api_key=settings.openai_api_key,
    )
    return llm.bind_tools(EXECUTIVE_TOOLS)


def executive_node(state: AgentState) -> AgentState:
    """The main executive agent node for LangGraph."""
    agent = create_executive_agent()

    messages = [SystemMessage(content=ROSE_SYSTEM_PROMPT)] + state["messages"]

    response = agent.invoke(messages)

    return {
        **state,
        "messages": state["messages"] + [response],
        "task_status": TaskStatus.RUNNING,
    }
