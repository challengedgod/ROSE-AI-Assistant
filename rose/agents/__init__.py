"""Agents subsystem: the specialist agents ROSE's executive delegates to."""

from rose.agents.executive import executive_node, create_executive_agent, EXECUTIVE_TOOLS
from rose.agents.research import research_node, create_research_agent, RESEARCH_TOOLS
from rose.agents.science import science_node, create_science_agent, SCIENCE_TOOLS
from rose.agents.coding import coding_node, create_coding_agent, CODING_TOOLS
from rose.agents.computer import computer_node, create_computer_agent, COMPUTER_TOOLS
from rose.agents.diagnostic import diagnostic_node, create_diagnostic_agent, DIAGNOSTIC_TOOLS
from rose.agents.verification import verification_node

__all__ = [
    "executive_node",
    "create_executive_agent",
    "EXECUTIVE_TOOLS",
    "research_node",
    "create_research_agent",
    "RESEARCH_TOOLS",
    "science_node",
    "create_science_agent",
    "SCIENCE_TOOLS",
    "coding_node",
    "create_coding_agent",
    "CODING_TOOLS",
    "computer_node",
    "create_computer_agent",
    "COMPUTER_TOOLS",
    "diagnostic_node",
    "create_diagnostic_agent",
    "DIAGNOSTIC_TOOLS",
    "verification_node",
]
