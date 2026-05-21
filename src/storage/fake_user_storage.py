from datetime import datetime
from typing import Dict

from src.models.user import User
from src.storage.user_storage import UserStorage, StorageError


class FakeUserStorage(UserStorage):
    def __init__(self, force_error: bool = False):
        self._force_error = force_error
        self._db: Dict[str, User] = {}
        self._id_counter = 0

    def save_user(self, user: User) -> User:
        if self._force_error:
            raise StorageError("Simulated database failure")

        self._id_counter += 1
        user_id = str(self._id_counter)

        new_user = User(
            first_name=user.first_name,
            last_name=user.last_name,
            email=user.email,
            password_hash=user.password_hash,
            university=user.university,
            user_id=user_id,
            created_at=datetime.now(),
        )

        self._db[user_id] = new_user
        return new_user
