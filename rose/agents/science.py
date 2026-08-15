"""Science agent: math, physics, and numerical calculations.

Uses the Python sandbox (with numpy/scipy/sympy/pandas available) to run
calculations and simulations rather than relying purely on LLM arithmetic.
"""

from langchain_core.messages import SystemMessage, HumanMessage
from rose.core.state import AgentState, TaskStatus
from rose.tools.python_sandbox import run_python_code

SCIENCE_TOOLS = [run_python_code]

SCIENCE_SYSTEM_PROMPT = """You are ROSE's Science Agent. You perform mathematical derivations,
physics calculations, and numerical/statistical analysis.

Rules:
- Never do non-trivial arithmetic in your head; write and run Python code (numpy, scipy,
  sympy, pandas are available) to compute results and verify them.
- Show your derivation/reasoning steps, then the code, then the verified numeric result.
- State units explicitly.
- Flag any assumptions or approximations you make."""


def create_science_agent(model_name: str = None):
    from langchain_openai import ChatOpenAI
    from rose.core.config import settings

    model_name = model_name or settings.reasoning_model
    llm = ChatOpenAI(model=model_name, temperature=0.0, openai_api_key=settings.openai_api_key)
    return llm.bind_tools(SCIENCE_TOOLS)


def science_node(state: AgentState) -> AgentState:
    """Perform the calculation/analysis needed for the current subtask."""
    agent = create_science_agent()

    objective = state.get("current_subtask") or state.get("task_objective") or ""
    messages = [
        SystemMessage(content=SCIENCE_SYSTEM_PROMPT),
        HumanMessage(content=f"Task: {objective}"),
    ]

    response = agent.invoke(messages)

    return {
        **state,
        "messages": state["messages"] + [response],
        "task_status": TaskStatus.RUNNING,
    }
