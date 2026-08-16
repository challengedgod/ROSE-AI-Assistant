from dataclasses import dataclass, replace
from typing import Literal


TaskDomain = Literal["research", "computer", "verification"]


@dataclass(frozen=True)
class TaskGraphState:
    task_id: int
    objective: str
    status: str
    domain: TaskDomain
    notes: list[str]


def classify_domain(objective: str) -> TaskDomain:
    text = objective.lower()
    if any(word in text for word in ("paper", "research", "study", "scientific", "compare")):
        return "research"
    if any(word in text for word in ("browser", "website", "app", "desktop", "file", "terminal")):
        return "computer"
    return "verification"


def research_node(state: TaskGraphState) -> TaskGraphState:
    return replace(state, notes=state.notes + ["research node queued"])


def computer_node(state: TaskGraphState) -> TaskGraphState:
    return replace(state, notes=state.notes + ["computer node queued"])


def verification_node(state: TaskGraphState) -> TaskGraphState:
    return replace(state, notes=state.notes + ["verification node queued"])


def run_task_graph(task_id: int, objective: str, status: str) -> TaskGraphState:
    state = TaskGraphState(
        task_id=task_id,
        objective=objective,
        status=status,
        domain=classify_domain(objective),
        notes=[],
    )
    if state.domain == "research":
        state = research_node(state)
    elif state.domain == "computer":
        state = computer_node(state)
    else:
        state = verification_node(state)
    return replace(state, status="planned")
