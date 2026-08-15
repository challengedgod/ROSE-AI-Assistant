"""Core subsystem: configuration, logging, persona, routing, and state."""

from rose.core.config import settings
from rose.core.persona import ROSE_SYSTEM_PROMPT, get_confidence_label
from rose.core.routing import TaskType, route_task, get_model_for_task
from rose.core.state import AgentState, TaskStatus

__all__ = [
    "settings",
    "ROSE_SYSTEM_PROMPT",
    "get_confidence_label",
    "TaskType",
    "route_task",
    "get_model_for_task",
    "AgentState",
    "TaskStatus",
]
