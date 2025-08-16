# domain/entities/task.py

from dataclasses import dataclass

@dataclass
class Task:
    id: str
    user_id: str
    name: str
    completed: bool = False

    def task_completed(self):
        self.completed = True
