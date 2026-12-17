from sqlalchemy import String
from sqlalchemy  import Mapped, mapped_column
from database import Base

class Task(Base):
    __tablename__ = "tasks"
    
    id = Mapped[int] = mapped_column(primay_key=True)
    category=Mapped[str] = mapped_column(String(100))
    title = Mapped [str] = mapped_column(String(200))
    description =  [str | None] = mapped_column(String(200))
    is_done: Mapped[bool] = mapped_column(default=False)