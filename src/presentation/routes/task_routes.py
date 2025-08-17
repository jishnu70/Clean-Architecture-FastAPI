# src/presentation/routes/task_routes.py

from src.application.dto.taskDto import TaskCreateDTO, TaskFetchDTO, TaskResponseDTO, TaskUpdateDTO
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated, Optional
from src.application.dto.userDto import UserCredentialsDTO
from src.application.useCases.task_use_cases import TaskUseCase
from src.domain.exceptions.task_exceptions import TaskAlreadyExistsError, TaskInsufficientData, TaskNotFoundError
from src.presentation.container import get_task_use_case
from src.presentation.dependencies import get_current_user

taskRouter = APIRouter(prefix="/task", tags=["Task"])

@taskRouter.get("/", response_model=list[TaskResponseDTO])
def get_all_task(
    user: Annotated[UserCredentialsDTO, Depends(get_current_user)],
    taskCase: Annotated[TaskUseCase, Depends(get_task_use_case)],
):
    return taskCase.get_all_task(user.id)

@taskRouter.post("/", response_model=TaskResponseDTO)
def create_new_task(
    user: Annotated[UserCredentialsDTO, Depends(get_current_user)],
    taskCase: Annotated[TaskUseCase, Depends(get_task_use_case)],
    payload: TaskCreateDTO
):
    try:
        return taskCase.create_new_task(user.id, payload)
    except TaskAlreadyExistsError as tae:
        raise HTTPException(status.HTTP_409_CONFLICT, detail=f"{str(tae)}")

@taskRouter.get("/{task_id}", response_model=TaskResponseDTO)
def get_task_by_id(
    user: Annotated[UserCredentialsDTO, Depends(get_current_user)],
    taskCase: Annotated[TaskUseCase, Depends(get_task_use_case)],
    task_id:str,
):
    try:
        return taskCase.get_task(user_id=user.id, task_id=task_id)
    except TaskInsufficientData as tid:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, detail=f"{str(tid)}")
    except TaskNotFoundError as tfe:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail=f"{str(tfe)}")

@taskRouter.get("/by-name/{task_name}", response_model=TaskResponseDTO)
def get_task_by_name(
    user: Annotated[UserCredentialsDTO, Depends(get_current_user)],
    taskCase: Annotated[TaskUseCase, Depends(get_task_use_case)],
    task_name:str,
):
    try:
        return taskCase.get_task(user_id=user.id, task_name=task_name)
    except TaskInsufficientData as tid:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, detail=f"{str(tid)}")
    except TaskNotFoundError as tfe:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail=f"{str(tfe)}")

@taskRouter.put("/{task_id}", response_model=TaskResponseDTO)
def update_task(
    user: Annotated[UserCredentialsDTO, Depends(get_current_user)],
    taskCase: Annotated[TaskUseCase, Depends(get_task_use_case)],
    task_id: str,
    payload: TaskUpdateDTO
):
    try:
        return taskCase.update_task(user.id, task_id, payload)
    except TaskInsufficientData as tid:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, detail=f"{str(tid)}")

@taskRouter.delete("/{task_id}")
def delete_task(
    user: Annotated[UserCredentialsDTO, Depends(get_current_user)],
    taskCase: Annotated[TaskUseCase, Depends(get_task_use_case)],
    task_id: str,
):
    try:
        return taskCase.delete_task(user.id, task_id)
    except TaskInsufficientData as tid:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, detail=f"{str(tid)}")
