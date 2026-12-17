from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import DeclarativeBase,sessionmaker

from config import settings


database_url = make_url(settings.database_url)
if database_url.drivername in {"postgresql", "postgresql+psycopg"}:
    database_url = database_url.set(drivername="postgresql+psycopg2")

engine = create_engine(database_url)

SessionLocal = sessionmaker(bind=engine,autoflush=False)

class Base(DeclarativeBase):
    """All your table classes inherit from this."""
    

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
