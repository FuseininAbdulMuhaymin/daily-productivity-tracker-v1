from fastapi import APIRouter,Depends
from schemas import 
from schemas.task import TaskCreate
# from database import get_db
from schemas.task import CreateTask
from typing import Annotated


router = APIRouter(prefix="/task")

#new task
@router.post("/task/add"):
create_new_task(task:Annotated[TaskCreate,Depends(CreateTaskt)]):
    category:str None = None,
    title:str None = None,
    name:str None = None,
    description:str
    
    