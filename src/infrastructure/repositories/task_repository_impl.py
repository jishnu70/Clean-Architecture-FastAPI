# src/infrastructure/repositories/task_repository_impl.py

from sqlalchemy.orm import Session
from src.domain.entities.task import Task
from src.domain.repository.taskRepository import TaskRepository
from src.infrastructure.database.models.task import TaskModel
from src.domain.exceptions.task_exceptions import TaskNotFoundError

class TaskRepositoryImpl(TaskRepository):
    def __init__(self, db:Session) -> None:
        self.db = db

    def _to_entity(self, task:TaskModel)->Task:
        return Task(
            id=task.id,
            name=task.task_name,
            user_id=task.user_id,
            completed=task.is_completed
        )

    def save(self, task: Task)->Task:
        new_task = TaskModel(
            task_name=task.name,
            user_id=task.user_id,
            is_completed=task.completed
        )
        self.db.add(new_task)
        self.db.commit()
        self.db.refresh(new_task)
        return self._to_entity(new_task)

    def get_by_id(self, task_id:str, user_id: str)->Task:
        fetch_task = self.db.query(TaskModel).filter_by(id=task_id, user_id=user_id).first()
        if not fetch_task:
            raise TaskNotFoundError("Data not found")
        return self._to_entity(fetch_task)

    def get_by_name(self, task_name:str, user_id: str)->Task:
        fetch_task = self.db.query(TaskModel).filter_by(user_id=user_id, task_name=task_name).first()
        if not fetch_task:
            raise TaskNotFoundError("Data not found")
        return self._to_entity(fetch_task)

    def update(self, new_task: Task)->Task:
        old_task = self.get_by_id(new_task.id, new_task.user_id)
        old_task = new_task
        self.db.commit()
        self.db.refresh(old_task)
        return old_task

    def delete(self, task: Task)->None:
        fetch_task = self.get_by_id(task_id=task.id, user_id=task.user_id)
        self.db.delete(fetch_task)
        self.db.flush()
        return

    def get_all_user_tasks(self, user_id: str)-> list[Task]:
        fetch_tasks = self.db.query(TaskModel).filter_by(user_id=user_id).all()
        user_task=[ self._to_entity(task) for task in fetch_tasks ]
        return user_task
