from enum import Enum


class TaskType(Enum):
    SIMPLE = "simple"
    REASONING = "reasoning"
    CODING = "coding"
    VISION = "vision"
    RESEARCH = "research"
    SCIENCE = "science"
    VERIFICATION = "verification"


SIMPLE_QUERIES = [
    "what time", "what is the weather", "what's the date",
    "who is", "define ", "how do you spell",
]

REASONING_KEYWORDS = [
    "analyze", "design", "architecture", "compare", "evaluate",
    "investigate", "research", "feasibility", "theoretical",
    "simulate", "calculate", "derive",
]

CODING_KEYWORDS = [
    "write code", "debug", "fix this code", "implement",
    "function", "class", "script", "program", "algorithm",
]


def _model_map():
    """Build the task-type -> model-name map lazily so importing this module
    never requires the settings (and therefore API keys) to be configured."""
    from rose.core.config import settings

    return {
        TaskType.SIMPLE: settings.fast_model,
        TaskType.REASONING: settings.reasoning_model,
        TaskType.CODING: settings.coding_model,
        TaskType.VISION: settings.vision_model,
        TaskType.RESEARCH: settings.reasoning_model,
        TaskType.SCIENCE: settings.reasoning_model,
        TaskType.VERIFICATION: settings.verification_model,
    }


def route_task(query: str) -> TaskType:
    q = query.lower()

    for keyword in CODING_KEYWORDS:
        if keyword in q:
            return TaskType.CODING

    for keyword in REASONING_KEYWORDS:
        if keyword in q:
            return TaskType.REASONING

    for keyword in SIMPLE_QUERIES:
        if keyword in q:
            return TaskType.SIMPLE

    # Default to reasoning for complex queries
    if len(q.split()) > 20:
        return TaskType.REASONING

    return TaskType.SIMPLE


def get_model_for_task(task_type: TaskType) -> str:
    from rose.core.config import settings

    return _model_map().get(task_type, settings.reasoning_model)
