from dataclasses import dataclass
from datetime import datetime
from typing import Optional

class InvalidUserError(Exception):
    pass

@dataclass
class User:
    first_name: str
    last_name: str
    email: str
    password_hash: str
    university: str
    user_id: Optional[str] = None
    created_at: Optional[datetime] = None

    def __post_init__(self):
        if not self.first_name or self.first_name.strip() == "":
            raise InvalidUserError("first_name cannot be empty or whitespace")

        if not self.last_name or self.last_name.strip() == "":
            raise InvalidUserError("last_name cannot be empty or whitespace")

        if not self.email:
            raise InvalidUserError("email cannot be empty")
        if "@" not in self.email:
            raise InvalidUserError("email must contain '@'")

        if not self.password_hash:
            raise InvalidUserError("password_hash cannot be empty")

        if not self.university or self.university.strip() == "":
            raise InvalidUserError("university cannot be empty or whitespace")
