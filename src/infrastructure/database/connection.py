# infrastructure/database/connection.py

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from src.infrastructure.system_config import config

DB_URL= config.DATABASE_URL
engine = create_engine(DB_URL, future=True, echo=True)
localSessions = sessionmaker(bind=engine, autocommit=False, autoflush=False)

Base = declarative_base()

def get_db():
    session = localSessions()
    try:
        yield session
    except Exception:
        session.rollback()
    finally:
        session.close()
