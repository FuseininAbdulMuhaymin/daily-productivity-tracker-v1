from sqlalchemy.orm import Session
from fastapi import HTTPException,status

def create_task(db)