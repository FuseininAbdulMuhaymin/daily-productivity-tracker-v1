from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime 

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    category: str | None = Field(default=None, max_length=100)
    description: str | None = Field(default=None, max_length=2000)
    start_time:datetime
    end_time:datetime
    
class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    category: str | None
    description: str | None
    is_done: bool

class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    category: str | None = Field(default=None, max_length=100)
    description: str | None = Field(default=None, max_length=2000)
    created_at:datetime
    start_time:datetime
    end_time:datetime
    is_done: bool | None = None
    