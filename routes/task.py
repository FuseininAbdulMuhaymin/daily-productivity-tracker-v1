from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from crud.task import (
    create_task,
    delete_task as delete_task_record,
    update_task as update_task_record,
    view_all_tasks,
    view_task_by_id,
)
from database import get_db
from schemas.task import Category, TaskCreate, TaskRead, TaskUpdate


router = APIRouter(prefix="/task", tags=["task"])


@router.post("/add", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_new_task(task_data: TaskCreate, db: Session = Depends(get_db)):
    return create_task(db, task_data)


@router.get("/categories", response_model=list[Category])
def list_categories():
    return [category.value for category in Category]



@router.get("/view_all", response_model=list[TaskRead])
def view_all_tasks_route(db: Session = Depends(get_db)):
    return view_all_tasks(db)


@router.get("/{task_id}", response_model=TaskRead)
def read_task_by_id(task_id: int, db: Session = Depends(get_db)):
    task = view_task_by_id(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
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


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task_route(task_id: int, db: Session = Depends(get_db)) -> None:
    deleted = delete_task_record(db, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
