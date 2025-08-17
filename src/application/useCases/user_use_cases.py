# domain/application/UserUseCases.py

from src.application.dto.userDto import LoginResponseDTO, RegisterResponseDTO, UserCredentialsDTO, UserLoginDTO, UserRegisterDTO
from src.application.services.auth_service import AuthService
from src.application.services.password_service import PasswordService
from src.domain.entities.user import User
from src.domain.exceptions.user_exceptions import PasswordNotMatchingError, UserAlreadyExist, UserCreationError, UserInvalidCredentials, UserInvalidToken, UserNotFound
from src.domain.repository.userRepository import UserRepository

class UserUseCases:
    __repo: UserRepository

    def __init__(self, user_repo: UserRepository, auth_service: AuthService, password_service: PasswordService) -> None:
        self.__repo = user_repo
        self.__auth_service = auth_service
        self.__pass_service = password_service

    def _to_credentials_dto(self, user: User)->UserCredentialsDTO:
        if user.id is None:
            raise UserCreationError("DB failed to create User or failed to generate ID")
        response_dto = UserCredentialsDTO(
            id = user.id,
            username=user.username,
            is_active=user.is_active
        )
        return response_dto

    def _to_dto(self, user: User)-> RegisterResponseDTO:
        cred_dto = self._to_credentials_dto(user)
        response_dto = RegisterResponseDTO(**cred_dto.__dict__)
        return response_dto

    def login_the_user(self, userDto: UserLoginDTO)->LoginResponseDTO:
        existing = self.__repo.get_user_by_name(userDto.username)
        if not self.__pass_service.verify_the_password(userDto.password, existing.hashed_password):
            raise UserInvalidCredentials("Invalid User credentials")
        access_token = self.__auth_service.create_access_token(existing)
        return LoginResponseDTO(access_token=access_token)

    def verify_user_credentials(self, token: str)->UserCredentialsDTO:
        user_id, username = self.__auth_service.verify_token(token)
        user = self.__repo.get_user_by_name(username)
        if str(user.id) != user_id:
            raise UserInvalidToken("Invalid jwt token from the user")
        return self._to_credentials_dto(user)

    def register_new_user(self, registerDto: UserRegisterDTO)->RegisterResponseDTO:
        if registerDto.password != registerDto.confirm_password:
            raise PasswordNotMatchingError("Passwords are not matching")
        try:
            existing = self.__repo.get_user_by_name(registerDto.username)
            if existing:
                raise UserAlreadyExist(f"{registerDto.username} already exists.")
        except UserNotFound:
            pass
        hashed_pwd = self.__pass_service.hash_the_password(registerDto.password)
        new_user = User(
            id=None,
            username=registerDto.username,
            hashed_password=hashed_pwd,
            is_active=True
        )
        saved_user = self.__repo.save_user(new_user)
        return self._to_dto(saved_user)
