# domain/entities/user.py

from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    id: Optional[str]
    username: str
    hashed_password: str
    is_active: bool
