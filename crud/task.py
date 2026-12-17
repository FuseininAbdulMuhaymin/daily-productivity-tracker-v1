from asyncio import tasks

from sqlalchemy.orm import Session
from sqlalchemy import select
from models.task import Task
from schemas.task import TaskCreate


def create_task(db: Session, task_data: TaskCreate) -> Task:
    task = Task(**task_data.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def view_all_tasks(db: Session) -> list[Task]:
    statement = select(Task)
    tasks = db.scalars(statement).all()
    return tasks

def view_task_by_id(db:Session,task_id:int) -> Task|None:
    statement = select(Task).where(Task.id==task_id)
    tasks = db.scalar(statement)
    return tasks

def update_task(db:Session,task_id:int) :
    statement = db.where task.id(Task.id = task_id)
    task = statement.scalar
    return task