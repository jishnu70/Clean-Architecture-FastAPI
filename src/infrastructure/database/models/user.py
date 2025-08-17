# infrastructure/database/models/User.py

from sqlalchemy import Boolean, String
from uuid import uuid4
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.infrastructure.database.models.base_model import Base_Model

class UserModel(Base_Model):
    __tablename__="users"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda:str(uuid4()))
    username: Mapped[str] = mapped_column(String, unique=True)
    hashed_password: Mapped[str] = mapped_column(String)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    tasks = relationship("TaskModel", back_populates="owner", cascade="all, delete, delete-orphan")
