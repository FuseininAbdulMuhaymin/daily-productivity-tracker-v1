from sqlalchemy import Column,Integer,String,ForeignKey
from database import Base


Class Task(Base):
    __tablename__ = "tasks"
    
    id = Mapped[int] = mapped_column(primay_key=True)
    category=Mapped[str] = mapped_column(String)
    title = Mapped [str] = mapped_column(String)
    name = Mapped[str] = mapped_column(String)
    description =  [str] = mapped_column(String)
    
setup = class 
a