from fastapi import APIRouter,Depends

from schemas.task import TaskCreate
# from database import get_db
from schemas.task import CreateTask
from typing import Annotated


router = APIRouter(prefix="/task")

#new task
# @router.post("/"):