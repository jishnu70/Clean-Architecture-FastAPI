# domain/application/TaskUseCase.py

from typing import Optional
from src.application.dto.taskDto import TaskCreateDTO, TaskResponseDTO, TaskUpdateDTO
from src.domain.entities.task import Task
from src.domain.exceptions.task_exceptions import TaskAlreadyExistsError, TaskNotFoundError
from src.domain.repository.taskRepository import TaskRepository
from src.domain.exceptions.task_exceptions import TaskInsufficientData


class TaskUseCase:
    __task_repo: TaskRepository

    def __init__(self, task_repo:TaskRepository) -> None:
        self.__task_repo = task_repo

    def _to_dto(self, task: Task)->TaskResponseDTO:
        task_dto = TaskResponseDTO(**task.__dict__)
        return task_dto

    def _to_entity(self, task_dto: TaskResponseDTO)->Task:
        task = Task(**task_dto.__dict__)
        return task

    def create_new_task(self, user_id: str, task_dto: TaskCreateDTO)->TaskResponseDTO:
        try:
            existing = self.__task_repo.get_by_name(task_name=task_dto.task_name, user_id=user_id)

            if existing:
                raise TaskAlreadyExistsError(f"Task '{task_dto.task_name}' already exists.")
        except TaskNotFoundError:
            pass
        new_task = Task(
            id=None,
            user_id=user_id,
            task_name=task_dto.task_name,
            is_completed=task_dto.is_completed
        )

        saved_task = self.__task_repo.save(new_task)
        return self._to_dto(saved_task)

    def get_task(self, user_id: str, task_id: Optional[str]=None, task_name: Optional[str]=None)->TaskResponseDTO:
        if not task_id and not task_name:
            raise TaskInsufficientData("Either task_id or task_name must be provided")

        if task_id:
            existing = self.__task_repo.get_by_id(task_id, user_id)
        else:
            existing = self.__task_repo.get_by_name(task_name, user_id)

        return self._to_dto(existing)

    def get_all_task(self, user_id: str)->list[TaskResponseDTO]:
        all_tasks = self.__task_repo.get_all_user_tasks(user_id)
        all_task_dto = list(self._to_dto(task) for task in all_tasks)
        return all_task_dto

    def update_task(
        self,
        user_id: str,
        task_id: str,
        update_dto: TaskUpdateDTO
    )->TaskResponseDTO:
        if not task_id:
            raise TaskInsufficientData("task_id must be provided")

        old_task_dto = self.get_task(user_id, task_id)
        if update_dto.new_name is None and update_dto.is_completed is None:
            raise TaskInsufficientData("Either new_Name or is_completed must be provided")

        old_task = self._to_entity(old_task_dto)

        if update_dto.new_name:
            old_task.change_task_name(update_dto.new_name)
        if update_dto.is_completed is not None:
            old_task.change_task_status(update_dto.is_completed)

        updated_task = self.__task_repo.update(old_task)
        return self._to_dto(updated_task)

    def delete_task(self, user_id: str, task_id: str):
        task_dto = self.get_task(user_id, task_id)
        task = self._to_entity(task_dto)
        self.__task_repo.delete(task)
