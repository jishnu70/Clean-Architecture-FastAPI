# src/presentation/container.py
from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from src.application.useCases.task_use_cases import TaskUseCase
from src.application.useCases.user_use_cases import UserUseCases
from src.infrastructure.database.connection import get_db
from src.infrastructure.services.password_service_impl import BcryptPasswordService
from src.infrastructure.system_config import config
from src.infrastructure.repositories.user_repository_impl import UserRepositoryImpl
from src.infrastructure.services.auth_service_impl import AuthServiceImpl
from src.infrastructure.repositories.task_repository_impl import TaskRepositoryImpl

SECRET_KEY = config.SECRET_KEY
ALGORITHM = config.JWT_ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def get_user_use_case(db: Annotated[Session, Depends(get_db)]):
    user_repo = UserRepositoryImpl(db)
    auth_service = AuthServiceImpl(SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES)
    password_service = BcryptPasswordService()
    return UserUseCases(user_repo=user_repo, auth_service=auth_service, password_service=password_service)

def get_task_use_case(db: Annotated[Session, Depends(get_db)]):
    task_repo = TaskRepositoryImpl(db)
    return TaskUseCase(task_repo)
