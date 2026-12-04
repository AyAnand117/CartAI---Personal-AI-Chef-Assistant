from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db.base import Base
import app.models

# Backen Directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Database file location
DB_PATH = BASE_DIR / "cartai.db"

# SQLite connection url
DATABASE_URL = f"sqlite:///{DB_PATH.as_posix()}"

# Creating SQLAlchemy engine
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread":False})

# Create databse sessions
SessionLocal = sessionmaker(bind=engine, autoflush=False,autocommit=False)

def get_db():
    """
    Provide a database session to API endpoints
    """
    db = SessionLocal()
    
    try:
        yield db
    finally:
        db.close()

def create_database():
    """
    Initialize all registered database tables.
    """

    Base.metadata.create_all(bind=engine)