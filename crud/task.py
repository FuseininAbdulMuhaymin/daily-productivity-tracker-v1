from sqlalchemy.orm import Session
from models.task import Task
from schemas.task import TaskCreate


def create_task(db:Session,task_data:TaskCreate)-> Task:
    task = Task(
        title = task_data.title,
        category = task_data.category,
        description = task_data.description,
    )
        
    db.add(task)
    db.commit()
    db.refresh(task) 
    
    return task
    
    