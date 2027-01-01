from pydantic import BaseModel,ConfigDict
from typing import Optional
from datetime import datetime

class Token(BaseModel):
    """What we send back to the user after login"""
    
    access_token:str
    token_type:str
    
class TokenData(BaseModel):
    """What is sotred in the token"""
    username: Optional[str] = None
    
class UserBase(BaseModel):
    email:str
    name: Optional[str] = None

class UserOut(UserBase):
    """What we show to the outside world (no passwords!)"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    email:str
    name: str
    created_at:datetime
    
class TokenOut(BaseModel):
    access_token:str
    token_type:str = "bearer"
    user:UserOut
    class Config:
        from_attributes = True
