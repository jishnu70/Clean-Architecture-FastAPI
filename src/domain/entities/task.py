# domain/entities/task.py

from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    id: Optional[str]
    user_id: str
    task_name: str
    is_completed: bool = False

    def change_task_name(self, new_name: str):
        self.task_name = new_name

    def change_task_status(self, is_completed: bool):
        self.is_completed = is_completed
