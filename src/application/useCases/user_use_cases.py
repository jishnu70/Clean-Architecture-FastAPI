# domain/application/UserUseCases.py

from src.application.dto.userDto import UserLoginDTO, UserRegisterDTO
from src.application.services.auth_service import AuthService
from src.application.services.password_service import PasswordService
from src.domain.entities.user import User
from src.domain.exceptions.user_exceptions import UserAlreadyExist, UserInvalidCredentials, UserInvalidToken
from src.domain.repository.userRepository import UserRepository

class UserUseCases:
    repo: UserRepository

    def __init__(self, user_repo: UserRepository, auth_service: AuthService, password_service: PasswordService) -> None:
        self.repo = user_repo
        self.auth_service = auth_service
        self.pass_service = password_service

    def login_the_user(self, userDto: UserLoginDTO)->str:
        existing = self.repo.get_user_by_name(userDto.username)
        if not self.pass_service.verify_the_password(userDto.password, existing.hashed_password):
            raise UserInvalidCredentials("Invalid User credentials")
        return self.auth_service.create_access_token(existing)

    def verify_user_credentials(self, token: str)->User:
        user_id, username = self.auth_service.verify_token(token)
        user = self.repo.get_user_by_name(username)
        if user.id != user_id:
            raise UserInvalidToken("Invalid jwt token from the user")
        return user

    def register_new_user(self, registerDto: UserRegisterDTO)->User:
        if registerDto.password != registerDto.confirm_password:
            raise
        existing = self.repo.get_user_by_name(registerDto.username)
        if existing:
            raise UserAlreadyExist(f"{registerDto.username} already exists.")
        hashed_pwd = self.pass_service.hash_the_password(registerDto.password)
        new_user = User(
            id=None,
            username=registerDto.username,
            hashed_password=hashed_pwd,
            is_active=True
        )
        saved_user = self.repo.save_user(new_user)
        return saved_user
