from sqlalchemy import select
from sqlalchemy.orm import Session

from models.task import Task
from schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, task_data: TaskCreate) -> Task:
    task = Task(**task_data.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def view_all_tasks(db: Session) -> list[Task]:
    statement = select(Task)
    return db.scalars(statement).all()


def view_task_by_id(db: Session, task_id: int) -> Task | None:
    statement = select(Task).where(Task.id == task_id)
    return db.scalar(statement)


def update_task(db: Session, task_id: int, task_data: TaskUpdate) -> Task | None:
    task = db.get(Task, task_id)
    if task is None:
        return None

    for field, value in task_data.model_dump(exclude_unset=True).items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int) -> bool:
    task = db.get(Task, task_id)
    if task is None:
        return False

    db.delete(task)
    db.commit()
    return True
