# infrastructure/database/models/Task.py

from uuid import uuid4
from sqlalchemy import Boolean, ForeignKey, String
from sqlalchemy.orm import relationship, Mapped, mapped_column
from src.infrastructure.database.models.base_model import Base_Model

class TaskModel(Base_Model):
    __tablename__="tasks"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda:str(uuid4()))
    task_name: Mapped[str] = mapped_column(String, unique=True)
    user_id: Mapped[str] = mapped_column(String, ForeignKey("users.id", ondelete="cascade"))
    is_completed: Mapped[bool] = mapped_column(Boolean, default=False)

    owner = relationship("UserModel", back_populates="tasks")
