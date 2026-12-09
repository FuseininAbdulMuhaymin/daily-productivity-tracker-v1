from sqlalchemy.orm import Session
from fastapi import HTTPException,status

def create_task(db:Depends(Session),task=TaskCreate):
    name:str
    title:str
    name:str 
    description:str 