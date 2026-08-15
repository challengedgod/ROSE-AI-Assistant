"""Computer agent: controls the browser and local files/applications on
behalf of the user (the "hands" of ROSE)."""

from langchain_core.messages import SystemMessage, HumanMessage
from rose.core.state import AgentState, TaskStatus
from rose.tools.browser import browse_website, click_element, fill_form
from rose.tools.filesystem import read_file, write_file, list_directory

COMPUTER_TOOLS = [browse_website, click_element, fill_form, read_file, write_file, list_directory]

COMPUTER_SYSTEM_PROMPT = """You are ROSE's Computer Agent. You operate a headless browser and the
local filesystem to complete tasks such as browsing websites, filling forms, and managing files.

Rules:
- Prefer read-only actions (browsing, reading files) whenever possible.
- Any action that submits data (form fills) is HIGH risk and must only be performed
  after explicit user approval has been confirmed by the orchestrator.
- Report exactly what you observed on each page/file before taking further action."""


def create_computer_agent(model_name: str = None):
    from langchain_openai import ChatOpenAI
    from rose.core.config import settings

    model_name = model_name or settings.reasoning_model
    llm = ChatOpenAI(model=model_name, temperature=0.1, openai_api_key=settings.openai_api_key)
    return llm.bind_tools(COMPUTER_TOOLS)


def computer_node(state: AgentState) -> AgentState:
    """Operate the browser/filesystem to satisfy the current subtask."""
    agent = create_computer_agent()

    objective = state.get("current_subtask") or state.get("task_objective") or ""
    messages = [
        SystemMessage(content=COMPUTER_SYSTEM_PROMPT),
        HumanMessage(content=f"Task: {objective}"),
    ]

    response = agent.invoke(messages)

    return {
        **state,
        "messages": state["messages"] + [response],
        "task_status": TaskStatus.RUNNING,
    }
