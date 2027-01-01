from datetime import date, datetime, time

from enum import Enum

from pydantic import BaseModel, ConfigDict, Field

class Category(str, Enum):
    LEARNING = "learning"
    REVISION = "revision"
    EXPLORING = "exploring"
    FUN = "fun"
    RANDOM = "random"

 
class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    category: Category
    description: str | None = Field(default=None, max_length=2000)
    start_time: time
    end_time: time


class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    # Keep reads tolerant of older rows that may predate the enum choices.
    category: str | None
    description: str | None
    created_at: datetime
    task_date: date
    start_time: time | None
    end_time: time | None
    is_done: bool


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    category: Category | None = None
    description: str | None = Field(default=None, max_length=2000)
    start_time: time | None = None
    end_time: time | None = None
    is_done: bool | None = None
