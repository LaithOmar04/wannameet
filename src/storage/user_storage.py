from src.models.user import User

class StorageError(Exception):
    pass

class UserStorage:
    def save_user(self, user: User) -> User:
        raise NotImplementedError
