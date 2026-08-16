from dataclasses import dataclass

from app.schemas import TaskRead


@dataclass(frozen=True)
class OrchestrationPlan:
    task_id: int
    objective: str
    next_action: str


def build_plan(task: TaskRead) -> OrchestrationPlan:
    return OrchestrationPlan(
        task_id=task.id,
        objective=task.objective,
        next_action="planned_for_delegate",
    )
