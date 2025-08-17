# src/presentation/routes/auth_routes.py

from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated
from src.application.dto.userDto import LoginResponseDTO, RegisterResponseDTO, UserLoginDTO, UserRegisterDTO
from src.application.useCases.user_use_cases import UserUseCases
from src.domain.exceptions.user_exceptions import UserAlreadyExist, UserInvalidCredentials
from src.presentation.container import get_user_use_case

authRouter = APIRouter(prefix="/auth", tags=["Auth"])

@authRouter.post("/register", response_model=RegisterResponseDTO)
def register_new_user(userCase: Annotated[UserUseCases, Depends(get_user_use_case)], payload: UserRegisterDTO):
    try:
        return userCase.register_new_user(payload)
    except UserAlreadyExist as uae:
        raise HTTPException(status.HTTP_409_CONFLICT, detail=f"{str(uae)}")

@authRouter.post("/login", response_model=LoginResponseDTO)
def login_user(userCase: Annotated[UserUseCases, Depends(get_user_use_case)], payload: UserLoginDTO):
    try:
        return userCase.login_the_user(payload)
    except UserInvalidCredentials as uic:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, detail=f"{str(uic)}")
