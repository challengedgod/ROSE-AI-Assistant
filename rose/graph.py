from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from rose.core.state import AgentState
from rose.agents.executive import executive_node, EXECUTIVE_TOOLS
from rose.agents.verification import verification_node


def should_continue(state: AgentState) -> str:
    """Decide what to do after the executive agent runs."""
    messages = state.get("messages", [])
    if not messages:
        return "end"

    last_message = messages[-1]

    # Check if we have tool calls
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"

    # Check if verification is needed
    if state.get("verification_required") and not state.get("verification_result"):
        return "verify"

    return "end"


def should_verify(state: AgentState) -> str:
    """After tool execution, check if verification is needed."""
    if state.get("findings") and not state.get("verification_result"):
        return "verify"
    return "executive"


def build_graph():
    graph = StateGraph(AgentState)

    # Add nodes
    tool_node = ToolNode(EXECUTIVE_TOOLS)

    graph.add_node("executive", executive_node)
    graph.add_node("tools", tool_node)
    graph.add_node("verify", verification_node)

    # Set entry point
    graph.set_entry_point("executive")

    # Add edges
    graph.add_conditional_edges(
        "executive",
        should_continue,
        {
            "tools": "tools",
            "verify": "verify",
            "end": END,
        }
    )

    graph.add_conditional_edges(
        "tools",
        should_verify,
        {
            "verify": "verify",
            "executive": "executive",
        }
    )

    graph.add_edge("verify", END)

    return graph.compile()


# Build the compiled graph. Node functions only construct their LLM clients
# lazily when invoked, so compiling the graph itself requires no API key or
# network access and is safe to do at import time.
rose_graph = build_graph()
