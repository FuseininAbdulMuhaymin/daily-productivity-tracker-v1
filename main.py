"""Application setup: create tables and register the route modules."""

from fastapi import FastAPI

import models  # noqa: F401 - registers model classes with SQLAlchemy
from database import Base, engine
from routes.user import router as user_router
from routes.task import router as task_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="productivity tracker v1")


@app.get("/")
def home():
    return {"message": "Go to /auth/google/login to sign in"}
 

app.include_router(user_router)
app.include_router(task_router)
