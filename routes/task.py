from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from crud.task import create_task, view_all_tasks, view_task_by_id
from database import get_db
from schemas.task import TaskCreate, TaskRead,TaskUpdate
from crud.task import (
    create_task,
    view_all_tasks,
    view_task_by_id,
    update_task as update_task_record,
)
from typing import Annotated

from fastapi import APIRouter, Body, Depends, HTTPException, status



router = APIRouter(prefix="/task", tags=["task"])


@router.post("/add", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_new_task(task_data: TaskCreate, db: Session = Depends(get_db)):
    return create_task(db, task_data)

@router.get("/view_all",response_model=list[TaskRead])
def veiw_all_tasks(db:Session = Depends(get_db)):
    return view_all_tasks(db)


@router.get("/{task_id},response_model=TaskRead")
def read_task_by_id (task_id:int,db:Session = Depends(get_db)):
    task = view_task_by_id(db,task_id)
    
    if task is None:
        raise HTTPException(status_code=404,detail="Task not found")
    
    return task



@router.patch("/{task_id}", response_model=TaskRead)
def update_task_route(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db),
):
    task = update_task_record(db, task_id, task_data)

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task
