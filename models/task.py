from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from sqlalchemy import DateTime, String, func


from database import Base


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    category: Mapped[str | None] = mapped_column(String(100), nullable=True)
    description: Mapped[str | None] = mapped_column(String(2000), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),nullable=False,server_default=func.now(),)
    start_time: Mapped[datetime] = mapped_column(DateTime(timezone=True),nullable=False,)
    end_time: Mapped[datetime] = mapped_column(DateTime(timezone=True),nullable=False,)  
    is_done: Mapped[bool] = mapped_column(default=False)
