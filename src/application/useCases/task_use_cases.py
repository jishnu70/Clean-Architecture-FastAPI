# domain/application/TaskUseCase.py

from typing import Optional
from uuid import uuid4
from src.domain.entities.task import Task
from src.domain.exceptions.task_exceptions import TaskAlreadyExistsError
from src.domain.repository.taskRepository import TaskRepository
from src.domain.exceptions.task_exceptions import TaskInsufficientData


class TaskUseCase:
    task_repo: TaskRepository

    def __init__(self, task_repo:TaskRepository) -> None:
        self.task_repo = task_repo

    def create_new_task(self, user_id: str, task_name: str)->Task:
        existing = self.task_repo.get_by_name(task_name=task_name, user_id=user_id)

        if existing:
            raise TaskAlreadyExistsError(f"Task '{task_name}' already exists.")
        new_task = Task(
            id=str(uuid4()),
            user_id=user_id,
            name=task_name
        )

        saved_task = self.task_repo.save(new_task)
        return saved_task

    def get_task(self, user_id: str, task_id: Optional[str]=None, task_name: Optional[str]=None)->Task:
        if not task_id and not task_name:
            raise TaskInsufficientData("Either task_id or task_name must be provided")

        if task_id:
            existing = self.task_repo.get_by_id(task_id, user_id)
        else:
            existing = self.task_repo.get_by_name(task_name, user_id)

        return existing

    def update_new_task(
        self,
        user_id: str,
        task_id: Optional[str]=None,
        task_name: Optional[str]=None,
        new_Name: Optional[str]=None,
        is_completed: Optional[bool]=None
    ):
        if not task_id and not task_name:
            raise TaskInsufficientData("Either task_id or task_name must be provided")

        old_task = self.get_task(user_id, task_id, task_name)
        if not new_Name and not is_completed:
            raise TaskInsufficientData("Either new_Name or is_completed must be provided")

        if new_Name:
            old_task.name = new_Name
        if is_completed is not None:
            old_task.completed=is_completed

        updated_task = self.task_repo.update(old_task)
        return updated_task

    def delete_task(self, user_id: str, task_id: Optional[str]=None,task_name: Optional[str]=None):
        task = self.get_task(user_id, task_id, task_name)

        self.task_repo.delete(task)
