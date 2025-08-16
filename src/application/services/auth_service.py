# src/application/services/auth_service.py

from abc import ABC, abstractmethod
from src.domain.entities.user import User

class AuthService(ABC):
    @abstractmethod
    def create_access_token(self, user_data: User)->str:
        pass

    @abstractmethod
    def verify_token(self, token:str)->tuple[str, str]:
        pass
