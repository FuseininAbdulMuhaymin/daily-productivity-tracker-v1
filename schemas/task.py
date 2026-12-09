from pydantic import BaseModel


class TaskCreate(BaseModel):
    category:str
    title:str
    name:str
    description:str
    
 