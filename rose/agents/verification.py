from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from rose.core.persona import get_confidence_label
from rose.core.state import AgentState

VERIFICATION_PROMPT = """You are ROSE's Verification Agent. Your role is to critically evaluate claims and findings.

For each claim presented to you:
1. Assess the quality and reliability of sources
2. Check for logical consistency
3. Identify contradictions or gaps in evidence
4. Assign a confidence score (0.0-1.0)
5. Distinguish between: established fact, strong evidence, probable, uncertain, hypothesis, speculation

Be skeptical but fair. If evidence is strong, say so. If claims are weak, flag them.
Always explain your confidence assessment."""


def verification_node(state: AgentState) -> AgentState:
    """Verify findings from research or analysis."""
    if not state.get("findings"):
        return {**state, "verification_result": {"status": "no_findings_to_verify"}}

    from rose.core.config import settings

    llm = ChatOpenAI(
        model=settings.verification_model,
        temperature=0.0,
        openai_api_key=settings.openai_api_key,
    )

    findings_text = "\n".join(state["findings"])
    sources_text = "\n".join([f"- {s.get('title', 'Unknown')}: {s.get('url', '')}" for s in state.get("sources", [])])

    verification_request = f"""Please verify these findings:

FINDINGS:
{findings_text}

SOURCES:
{sources_text}

Provide:
1. Overall confidence score (0.0-1.0)
2. Per-finding assessment
3. Any contradictions or gaps
4. Recommended confidence label"""

    from langchain_core.messages import HumanMessage
    response = llm.invoke([
        SystemMessage(content=VERIFICATION_PROMPT),
        HumanMessage(content=verification_request),
    ])

    # Extract a confidence score from response (simplified)
    confidence = 0.7  # Default; in production, parse from response

    return {
        **state,
        "verification_result": {
            "assessment": response.content,
            "confidence": confidence,
            "label": get_confidence_label(confidence),
        },
        "confidence_score": confidence,
    }
