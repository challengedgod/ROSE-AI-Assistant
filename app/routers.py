from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.crud import create_task, list_tasks, update_task_status
from app.deps import get_db
from app.graph import run_task_graph
from app.schemas import TaskCreate, TaskRead, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", response_model=TaskRead)
def post_task(payload: TaskCreate, db: Session = Depends(get_db)) -> TaskRead:
    task = create_task(db, payload.objective)
    planned = run_task_graph(task.id, task.objective, task.status)
    update_task_status(db, task.id, planned.status)
    task = db.get(type(task), task.id)
    if task is None:
        raise HTTPException(status_code=500, detail="Task creation failed")
    return TaskRead(id=task.id, objective=task.objective, status=task.status)


@router.get("", response_model=list[TaskRead])
def get_tasks(db: Session = Depends(get_db)) -> list[TaskRead]:
    return [TaskRead(id=t.id, objective=t.objective, status=t.status) for t in list_tasks(db)]


@router.patch("/{task_id}", response_model=TaskRead)
def patch_task(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db)) -> TaskRead:
    task = update_task_status(db, task_id, payload.status)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskRead(id=task.id, objective=task.objective, status=task.status)
