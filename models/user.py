from datetime import datetime,timezone
from typing import Optional
from unittest.mock import Base
from sqlalchemy import DateTime,String
from sqlalchemy.orm import Mapped,mapped_column
from database import  Base 



class User(Base):
    __tablename__ = "users"
    
    id:Mapped[int] = mapped_column(primary_key=True)
    email:Mapped[str] = mapped_column(String,unique=True,index=True)
    name = Mapped[str] = mapped_column(String,unique=True)
    google_id:Mapped[str] = mapped_column(String,unique=True,index=True)
    created_at:Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc)
        )