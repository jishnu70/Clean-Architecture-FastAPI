# src/infrastructure/services/password_service_impl.py

from passlib.context import CryptContext
from src.application.services.password_service import PasswordService

class BcryptPasswordService(PasswordService):
    def __init__(self) -> None:
        self.pwd_context = CryptContext(schemes=["bcrypt"], deprecated = "auto")

    def hash_the_password(self, plain_password: str) -> str:
        return self.pwd_context.hash(plain_password)

    def verify_the_password(self, plain_password: str, hashed_password: str) -> bool:
        return self.pwd_context.verify(plain_password, hashed_password)
