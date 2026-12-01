import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Laad .env vanuit de backend-map
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

# Haal de database URL op
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not configured")

# Maak de database engine
engine = create_engine(DATABASE_URL)

# Maak een factory voor database sessies
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Basis voor al onze database modellen
class Base(DeclarativeBase):
    pass


# Database dependency voor FastAPI
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
