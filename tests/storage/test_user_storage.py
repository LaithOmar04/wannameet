import pytest
from src.models.user import User
from src.storage.fake_user_storage import FakeUserStorage
from src.storage.user_storage import StorageError

def test_save_valid_user_returns_new_user_with_generated_id():
    storage = FakeUserStorage()
    user = User(
        first_name="John",
        last_name="Doe",
        email="john.doe@example.com",
        password_hash="hashed_password",
        university="Test University",
    )

    saved_user = storage.save_user(user)

    assert saved_user.user_id is not None
    assert saved_user.created_at is not None
    assert saved_user is not user


def test_saved_user_has_created_at_populated():
    storage = FakeUserStorage()
    user = User(
        first_name="Jane",
        last_name="Doe",
        email="jane.doe@example.com",
        password_hash="hashed_password",
        university="Test University",
    )

    saved_user = storage.save_user(user)

    assert saved_user.created_at is not None


def test_saved_user_preserves_original_field_values():
    storage = FakeUserStorage()
    user = User(
        first_name="Alice",
        last_name="Smith",
        email="alice.smith@example.com",
        password_hash="another_hash",
        university="Another University",
    )

    saved_user = storage.save_user(user)

    assert saved_user.first_name == user.first_name
    assert saved_user.last_name == user.last_name
    assert saved_user.email == user.email
    assert saved_user.password_hash == user.password_hash
    assert saved_user.university == user.university


def test_saving_multiple_users_increments_ids_correctly():
    storage = FakeUserStorage()
    user1 = User("First", "User", "first@user.com", "pass1", "Uni1")
    user2 = User("Second", "User", "second@user.com", "pass2", "Uni2")

    saved_user1 = storage.save_user(user1)
    saved_user2 = storage.save_user(user2)

    assert saved_user1.user_id == "1"
    assert saved_user2.user_id == "2"
    assert saved_user1.user_id != saved_user2.user_id


def test_save_user_raises_storageerror_when_forced():
    storage = FakeUserStorage(force_error=True)
    user = User("Test", "User", "test@user.com", "password", "University")

    with pytest.raises(StorageError):
        storage.save_user(user)


def test_saved_user_is_stored_in_internal_db():
    storage = FakeUserStorage()
    user = User("DB", "Test", "db@test.com", "db_pass", "DB University")

    saved_user = storage.save_user(user)

    assert saved_user.user_id in storage._db
    assert storage._db[saved_user.user_id] == saved_user


def test_save_user_does_not_mutate_the_input_user_object():
    storage = FakeUserStorage()
    user = User(
        first_name="Immutable",
        last_name="Test",
        email="immutable@test.com",
        password_hash="immutable_pass",
        university="Immutable University",
    )

    storage.save_user(user)

    assert user.user_id is None
    assert user.created_at is None