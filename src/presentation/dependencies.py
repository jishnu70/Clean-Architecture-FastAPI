# src/presentation/dependencies.py

from fastapi import Depends, HTTPException, status
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer
from src.application.useCases.user_use_cases import UserUseCases
from src.domain.exceptions.user_exceptions import UserInvalidToken, UserNotFound
from src.presentation.container import get_user_use_case

oauth2_schema = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(
    token: Annotated[str, Depends(oauth2_schema)],
    useCase: Annotated[UserUseCases, Depends(get_user_use_case)]
):
    try:
        return useCase.verify_user_credentials(token)
    except (UserInvalidToken, UserNotFound, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token or user",
            headers={"WWW-Authenticate": "Bearer"},
        )
