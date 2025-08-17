# src/application/dto/taskDto.py

from typing import Optional
from pydantic import BaseModel, ConfigDict

class TaskCreateDTO(BaseModel):
    task_name: str
    is_completed: bool = False

class TaskResponseDTO(BaseModel):
    id: str
    user_id: str
    task_name: str
    is_completed: bool

    model_config = ConfigDict(from_attributes=True)

class TaskUpdateDTO(BaseModel):
    new_name: Optional[str] = None
    is_completed: Optional[bool] = None

class TaskFetchDTO(BaseModel):
    task_name: str
