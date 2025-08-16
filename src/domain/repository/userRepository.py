# domain/Repository/UserRepository.py

from abc import ABC, abstractmethod
from src.domain.entities.user import User

class UserRepository(ABC):
    @abstractmethod
    def save_user(self, user: User) -> User:
        """Save user to storage"""
        pass

    @abstractmethod
    def get_user_by_name(self, user_name:str)->User:
        """Find user by user_name"""
        pass
