# domain/Repository/TaskRepository.py

from abc import ABC, abstractmethod
from src.domain.entities.task import Task

class TaskRepository(ABC):
    @abstractmethod
    def save(self, task: Task)->Task:
        pass

    @abstractmethod
    def get_by_id(self, task_id:str, user_id: str)->Task:
        pass

    @abstractmethod
    def get_by_name(self, task_name:str, user_id: str)->Task:
        pass

    @abstractmethod
    def update(self, new_task: Task)->Task:
        pass

    @abstractmethod
    def delete(self, task: Task)->None:
        pass

    @abstractmethod
    def get_all_user_tasks(self, user_id: str)-> list[Task]:
        pass
