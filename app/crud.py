from sqlalchemy.orm import Session

from app.models import Task


def create_task(db: Session, objective: str) -> Task:
    task = Task(objective=objective, status="pending")
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def list_tasks(db: Session) -> list[Task]:
    return db.query(Task).order_by(Task.id.desc()).all()


def update_task_status(db: Session, task_id: int, status: str) -> Task | None:
    task = db.get(Task, task_id)
    if task is None:
        return None
    task.status = status
    db.commit()
    db.refresh(task)
    return task
