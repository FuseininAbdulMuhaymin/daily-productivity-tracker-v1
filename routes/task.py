from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from crud.task import create_task
from database import get_db
from models.task import Task
from schemas.task import TaskCreate


router = APIRouter(prefix="/task",tags=["task"]) 

@router.post("/add",response_model=Task,status_code=status.HTTP_201_CREATED)
def create_new_task(
    task_data:TaskCreate,
    db:Session = Depends (get_db)
):
    
    return create_task(db,task_data)