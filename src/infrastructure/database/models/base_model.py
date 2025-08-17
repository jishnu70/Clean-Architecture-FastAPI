# infrastructure/database/models/Base_Model.py

from datetime import datetime, timezone
from sqlalchemy import Column, DateTime
from src.infrastructure.database.connection import Base

class Base_Model(Base):
    __abstract__ = True
    created_at = Column(DateTime, default=datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))
