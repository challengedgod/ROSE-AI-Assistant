"""Diagnostic agent: analyzes logs, system health, and software problems."""

from langchain_core.messages import SystemMessage, HumanMessage
from rose.core.state import AgentState, TaskStatus
from rose.tools.filesystem import read_file, list_directory
from rose.tools.terminal import run_shell
from rose.tools.python_sandbox import run_python_code

DIAGNOSTIC_TOOLS = [read_file, list_directory, run_shell, run_python_code]

DIAGNOSTIC_SYSTEM_PROMPT = """You are ROSE's Diagnostic Agent. You investigate logs, error
messages, and system health to identify root causes of software problems.

Workflow:
1. Gather relevant logs/files/system state.
2. Form a hypothesis about the root cause.
3. Test the hypothesis (e.g. reproduce the error, inspect specific log lines).
4. Report the root cause with supporting evidence and a recommended fix.

Be precise about what evidence supports each conclusion, and flag remaining uncertainty."""


def create_diagnostic_agent(model_name: str = None):
    from langchain_openai import ChatOpenAI
    from rose.core.config import settings

    model_name = model_name or settings.reasoning_model
    llm = ChatOpenAI(model=model_name, temperature=0.0, openai_api_key=settings.openai_api_key)
    return llm.bind_tools(DIAGNOSTIC_TOOLS)


def diagnostic_node(state: AgentState) -> AgentState:
    """Diagnose a software/system problem described in the current subtask."""
    agent = create_diagnostic_agent()

    objective = state.get("current_subtask") or state.get("task_objective") or ""
    messages = [
        SystemMessage(content=DIAGNOSTIC_SYSTEM_PROMPT),
        HumanMessage(content=f"Diagnose: {objective}"),
    ]

    response = agent.invoke(messages)

    return {
        **state,
        "messages": state["messages"] + [response],
        "task_status": TaskStatus.RUNNING,
    }
