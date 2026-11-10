from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase,sessionmaker
from config import Settings


engine = create_engine(
    Settings.database_url,
    # connect_args={"check_same_thread":False} 
)

SessionLocal = sessionmaker(bind=engine,autoflush=False)

class Base(DeclarativeBase):
    """All your table classes inherit from this."""
    

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()