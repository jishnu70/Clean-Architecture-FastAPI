# src/infrastructure/services/auth_service_impl.py

import jwt
from datetime import datetime, timedelta, timezone
from src.domain.entities.user import User
from src.application.services.auth_service import AuthService


class AuthServiceImpl(AuthService):
    def __init__(self, secret_key: str, algorithm: str, expires_minutes: int):
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.expires_minutes = expires_minutes

    def create_access_token(self, user_data: User)->str:
        expire = datetime.now(timezone.utc) + timedelta(minutes=self.expires_minutes)
        payload = {
            "sub": str(user_data.id),
            "username": user_data.username,
            "exp": expire
        }
        return jwt.encode(payload, self.secret_key, algorithm=self.algorithm)

    def verify_token(self, token: str) -> tuple[str, str]:
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            user_id: str = payload.get("sub")
            username: str = payload.get("username")
            return (user_id, username)
        except jwt.PyJWTError as e:
            raise ValueError("Invalid token") from e
