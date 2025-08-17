# src/infrastructure/repositories/user_repository_impl.py

from sqlalchemy.orm.session import Session
from src.domain.entities.user import User
from src.domain.exceptions.user_exceptions import UserNotFound
from src.domain.repository.userRepository import UserRepository
from src.infrastructure.database.models.user import UserModel

class UserRepositoryImpl(UserRepository):
    def __init__(self, db: Session) -> None:
        self.db = db

    def _to_entity(self, db_user: UserModel)->User:
        return User(
            id=db_user.id,
            username=db_user.username,
            hashed_password=db_user.hashed_password,
            is_active=db_user.is_active
        )

    def save_user(self, user: User)->User:
        db_user = UserModel(
            username=user.username,
            hashed_password=user.hashed_password,
            is_active=user.is_active
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return self._to_entity(db_user)

    def get_user_by_name(self, user_name: str) -> User:
        db_user = self.db.query(UserModel).filter_by(username=user_name).first()

        if not db_user:
            raise UserNotFound(f"User: {user_name} not found")
        return self._to_entity(db_user)
