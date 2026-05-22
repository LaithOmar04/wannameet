import pytest
from datetime import datetime
from src.engine.pin_engine import PinEngine, PinEngineError, MAX_TITLE_LENGTH, MAX_DESCRIPTION_LENGTH
from src.models.pin import Pin
from src.storage.fake_pin_storage import FakePinStorage

# Test data
VALID_USER_ID = "user-123"
VALID_TITLE = "Let's grab a coffee"
VALID_DESCRIPTION = "Meeting at the new cafe on Main St."
VALID_CATEGORY = "food"
VALID_LAT = 34.0522
VALID_LNG = -118.2437

@pytest.fixture
def pin_engine() -> PinEngine:
    """Provides a PinEngine instance with a clean FakePinStorage."""
    return PinEngine(storage=FakePinStorage())

def test_create_pin_valid(pin_engine: PinEngine):
    """
    Tests that a valid pin is created successfully.
    """
    # 1. Call create_pin
    created_pin = pin_engine.create_pin(
        title=VALID_TITLE,
        description=VALID_DESCRIPTION,
        category=VALID_CATEGORY,
        lat=VALID_LAT,
        lng=VALID_LNG,
        user_id=VALID_USER_ID,
    )

    # 2. Verify the returned object
    assert isinstance(created_pin, Pin)
    assert created_pin.pin_id is not None
    assert created_pin.created_at is not None
    assert created_pin.expires_at is not None

    # 3. Verify data is preserved
    assert created_pin.title == VALID_TITLE
    assert created_pin.description == VALID_DESCRIPTION
    assert created_pin.category == VALID_CATEGORY
    assert created_pin.lat == VALID_LAT
    assert created_pin.lng == VALID_LNG
    assert created_pin.user_id == VALID_USER_ID

def test_create_pin_invalid_category(pin_engine: PinEngine):
    """
    Tests that creating a pin with an invalid category raises PinEngineError.
    """
    with pytest.raises(PinEngineError, match="invalid category 'unknown'"):
        pin_engine.create_pin(
            title=VALID_TITLE,
            description=VALID_DESCRIPTION,
            category="unknown",
            lat=VALID_LAT,
            lng=VALID_LNG,
            user_id=VALID_USER_ID,
        )

def test_create_pin_title_too_long(pin_engine: PinEngine):
    """
    Tests that a title exceeding MAX_TITLE_LENGTH raises PinEngineError.
    """
    long_title = "a" * (MAX_TITLE_LENGTH + 1)
    with pytest.raises(PinEngineError, match=f"title max length = {MAX_TITLE_LENGTH}"):
        pin_engine.create_pin(
            title=long_title,
            description=VALID_DESCRIPTION,
            category=VALID_CATEGORY,
            lat=VALID_LAT,
            lng=VALID_LNG,
            user_id=VALID_USER_ID,
        )

def test_create_pin_description_too_long(pin_engine: PinEngine):
    """
    Tests that a description exceeding MAX_DESCRIPTION_LENGTH raises PinEngineError.
    """
    long_description = "a" * (MAX_DESCRIPTION_LENGTH + 1)
    with pytest.raises(PinEngineError, match=f"description max length = {MAX_DESCRIPTION_LENGTH}"):
        pin_engine.create_pin(
            title=VALID_TITLE,
            description=long_description,
            category=VALID_CATEGORY,
            lat=VALID_LAT,
            lng=VALID_LNG,
            user_id=VALID_USER_ID,
        )

def test_create_pin_expiration_assigned(pin_engine: PinEngine):
    """
    Tests that expires_at is correctly assigned and is in the future.
    """
    pin = pin_engine.create_pin(
        title=VALID_TITLE,
        description=VALID_DESCRIPTION,
        category=VALID_CATEGORY,
        lat=VALID_LAT,
        lng=VALID_LNG,
        user_id=VALID_USER_ID,
    )
    assert pin.expires_at is not None
    assert pin.created_at is not None
    assert pin.expires_at > pin.created_at
    # Also check against current time to be sure
    assert pin.expires_at > datetime.now(pin.expires_at.tzinfo)


def test_create_pin_storage_failure(mocker):
    """
    Tests that PinEngineError is raised if the storage layer fails.
    """
    # 1. Setup a storage that is forced to fail
    failing_storage = FakePinStorage(force_error=True)
    engine = PinEngine(storage=failing_storage)

    # 2. Verify that the engine propagates the error
    with pytest.raises(PinEngineError, match="Failed to save pin"):
        engine.create_pin(
            title=VALID_TITLE,
            description=VALID_DESCRIPTION,
            category=VALID_CATEGORY,
            lat=VALID_LAT,
            lng=VALID_LNG,
            user_id=VALID_USER_ID,
        )
