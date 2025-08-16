# src/application/services/password_service.py

from abc import ABC, abstractmethod

class PasswordService(ABC):
    @abstractmethod
    def hash_the_password(self, plain_password:str)->str:
        pass

    @abstractmethod
    def verify_the_password(self, plain_password: str, hashed_password: str)->bool:
        pass
