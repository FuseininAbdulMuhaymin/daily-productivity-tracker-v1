from datetime import date, datetime, time

from pydantic import BaseModel, ConfigDict, Field


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    category: str | None = Field(default=None, max_length=100)
    description: str | None = Field(default=None, max_length=2000)
    start_time: time
    end_time: time


class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    category: str | None
    description: str | None
    created_at: datetime
    task_date: date
    start_time: time | None
    end_time: time | None
    is_done: bool


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    category: str | None = Field(default=None, max_length=100)
    description: str | None = Field(default=None, max_length=2000)
    start_time: time | None = None
    end_time: time | None = None
    is_done: bool | None = None
