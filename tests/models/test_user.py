import pytest
from src.models.user import User, InvalidUserError
from datetime import datetime

def test_valid_user_is_created_successfully():
    user = User(
        first_name="John",
        last_name="Doe",
        email="john.doe@example.com",
        password_hash="hashed_password_123",
        university="Example University"
    )

    assert user.first_name == "John"
    assert user.last_name == "Doe"
    assert user.email == "john.doe@example.com"
    assert user.password_hash == "hashed_password_123"
    assert user.university == "Example University"
    assert user.user_id is None
    assert user.created_at is None

@pytest.mark.parametrize("first_name", [None, "", "   "])
def test_user_raises_error_when_first_name_is_invalid(first_name):
    with pytest.raises(InvalidUserError, match="first_name cannot be empty or whitespace"):
        User(
            first_name=first_name,
            last_name="Doe",
            email="john.doe@example.com",
            password_hash="hashed_password_123",
            university="Example University"
        )

@pytest.mark.parametrize("last_name", [None, "", "   "])
def test_user_raises_error_when_last_name_is_invalid(last_name):
    with pytest.raises(InvalidUserError, match="last_name cannot be empty or whitespace"):
        User(
            first_name="John",
            last_name=last_name,
            email="john.doe@example.com",
            password_hash="hashed_password_123",
            university="Example University"
        )

@pytest.mark.parametrize("email", [None, ""])
def test_user_raises_error_when_email_is_empty(email):
    with pytest.raises(InvalidUserError, match="email cannot be empty"):
        User(
            first_name="John",
            last_name="Doe",
            email=email,
            password_hash="hashed_password_123",
            university="Example University"
        )

def test_user_raises_error_when_email_format_is_invalid():
    with pytest.raises(InvalidUserError, match="email must contain '@'"):
        User(
            first_name="John",
            last_name="Doe",
            email="john.doeexample.com",
            password_hash="hashed_password_123",
            university="Example University"
        )

@pytest.mark.parametrize("password_hash", [None, ""])
def test_user_raises_error_when_password_hash_is_empty(password_hash):
    with pytest.raises(InvalidUserError, match="password_hash cannot be empty"):
        User(
            first_name="John",
            last_name="Doe",
            email="john.doe@example.com",
            password_hash=password_hash,
            university="Example University"
        )

@pytest.mark.parametrize("university", [None, "", "   "])
def test_user_raises_error_when_university_is_invalid(university):
    with pytest.raises(InvalidUserError, match="university cannot be empty or whitespace"):
        User(
            first_name="John",
            last_name="Doe",
            email="john.doe@example.com",
            password_hash="hashed_password_123",
            university=university
        )

def test_user_allows_optional_user_id_and_created_at():
    user_id = "test_user_123"
    created_at_dt = datetime.now()

    # Test with explicit None for user_id and created_at
    user_default = User(
        first_name="Jane",
        last_name="Smith",
        email="jane.smith@example.com",
        password_hash="another_hashed_password",
        university="Another University",
        user_id=None,
        created_at=None
    )
    assert user_default.user_id is None
    assert user_default.created_at is None

    # Test with actual values for user_id and created_at
    user_with_values = User(
        first_name="Jane",
        last_name="Smith",
        email="jane.smith@example.com",
        password_hash="another_hashed_password",
        university="Another University",
        user_id=user_id,
        created_at=created_at_dt
    )
    assert user_with_values.user_id == user_id
    assert user_with_values.created_at == created_at_dt
