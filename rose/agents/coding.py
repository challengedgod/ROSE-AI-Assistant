"""Coding agent: writes, runs, and debugs code."""

from langchain_core.messages import SystemMessage, HumanMessage
from rose.core.state import AgentState, TaskStatus
from rose.tools.python_sandbox import run_python_code
from rose.tools.filesystem import read_file, write_file, list_directory
from rose.tools.terminal import run_shell

CODING_TOOLS = [run_python_code, read_file, write_file, list_directory, run_shell]

CODING_SYSTEM_PROMPT = """You are ROSE's Coding Agent. You write, execute, and debug code.

Workflow:
1. Write the smallest correct implementation for the task.
2. Run it in the sandbox to verify it works.
3. If it fails, read the error, fix the code, and re-run.
4. Report the final working code along with the verified output.

Only write files inside the workspace directory. Never run destructive shell commands."""


def create_coding_agent(model_name: str = None):
    from langchain_openai import ChatOpenAI
    from rose.core.config import settings

    model_name = model_name or settings.coding_model
    llm = ChatOpenAI(model=model_name, temperature=0.1, openai_api_key=settings.openai_api_key)
    return llm.bind_tools(CODING_TOOLS)


def coding_node(state: AgentState) -> AgentState:
    """Write/run/debug code to satisfy the current subtask."""
    agent = create_coding_agent()

    objective = state.get("current_subtask") or state.get("task_objective") or ""
    messages = [
        SystemMessage(content=CODING_SYSTEM_PROMPT),
        HumanMessage(content=f"Coding task: {objective}"),
    ]

    response = agent.invoke(messages)

    return {
        **state,
        "messages": state["messages"] + [response],
        "task_status": TaskStatus.RUNNING,
    }
