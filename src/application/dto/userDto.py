# src/application/dto/userDto.py

from pydantic import BaseModel, model_validator
from src.domain.exceptions.user_exceptions import PasswordNotMatchingError

class UserRegisterDTO(BaseModel):
    username: str
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def compare_password(self):
        if self.password != self.confirm_password:
            raise PasswordNotMatchingError("Passwords are not matching")
        return self

class UserLoginDTO(BaseModel):
    username: str
    password: str

class LoginResponseDTO(BaseModel):
    access_token: str
    type: str = "bearer"

class UserCredentialsDTO(BaseModel):
    id: str
    username: str
    is_active: bool

class RegisterResponseDTO(UserCredentialsDTO):
    account_status: str = "New user created"
