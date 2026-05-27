import pytest
from datetime import datetime, timedelta, timezone
from src.engine.pin_engine import PinEngine, PinEngineError, MAX_TITLE_LENGTH, MAX_DESCRIPTION_LENGTH, MAX_SEARCH_RADIUS_KM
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

class TestGetNearbyPins:
    @pytest.mark.parametrize("lat, lng, radius, expected_error", [
        (90.1, VALID_LNG, 1, "latitude must be within"),
        (-90.1, VALID_LNG, 1, "latitude must be within"),
        (VALID_LAT, 180.1, 1, "longitude must be within"),
        (VALID_LAT, -180.1, 1, "longitude must be within"),
        (VALID_LAT, VALID_LNG, 0, "radius must be > 0"),
        (VALID_LAT, VALID_LNG, -1, "radius must be > 0"),
        (VALID_LAT, VALID_LNG, MAX_SEARCH_RADIUS_KM + 1, f"radius must be <= {MAX_SEARCH_RADIUS_KM}"),
    ])
    def test_get_nearby_pins_invalid_inputs(self, pin_engine: PinEngine, lat: float, lng: float, radius: float, expected_error: str):
        """Tests that get_nearby_pins raises PinEngineError for invalid inputs."""
        with pytest.raises(PinEngineError, match=expected_error):
            pin_engine.get_nearby_pins(lat=lat, lng=lng, radius=radius)

    def test_get_nearby_pins_no_pins_in_storage(self, pin_engine: PinEngine):
        """Tests that an empty list is returned when no pins exist in storage."""
        pins = pin_engine.get_nearby_pins(lat=VALID_LAT, lng=VALID_LNG, radius=1)
        assert pins == []

    def test_get_nearby_pins_excludes_expired_pins(self, pin_engine: PinEngine):
        """Tests that expired pins are not included in the results."""
        # 1. Create an active pin that should be returned
        active_pin = pin_engine.create_pin(
            title="Active Pin",
            description="This is an active pin.",
            category="other",
            lat=VALID_LAT,
            lng=VALID_LNG,
            user_id="user-active"
        )
        # 2. Manually create and save an expired pin
        expired_pin = Pin(
            title="Expired Pin",
            description="This pin is expired.",
            category="other",
            lat=VALID_LAT,
            lng=VALID_LNG,
            user_id="user-expired",
            expires_at=datetime.now(timezone.utc) - timedelta(hours=1)
        )
        pin_engine._storage.save_pin(expired_pin)

        # 3. Get nearby pins
        pins = pin_engine.get_nearby_pins(lat=VALID_LAT, lng=VALID_LNG, radius=1)

        # 4. Verify only the active pin is returned
        assert len(pins) == 1
        assert pins[0].pin_id == active_pin.pin_id

    def test_get_nearby_pins_excludes_pins_outside_radius(self, pin_engine: PinEngine):
        """Tests that pins located outside the search radius are excluded."""
        pin_engine.create_pin(
            title="Distant Pin",
            description="This pin is too far.",
            category="other",
            lat=VALID_LAT + 1.5,
            lng=VALID_LNG,
            user_id="user-far"
        )
        pins = pin_engine.get_nearby_pins(lat=VALID_LAT, lng=VALID_LNG, radius=1)
        assert pins == []

    def test_get_nearby_pins_includes_pins_inside_radius(self, pin_engine: PinEngine):
        """Tests that multiple pins within the radius are correctly returned."""
        pin1 = pin_engine.create_pin("Pin 1", "desc", "other", VALID_LAT + 0.1, VALID_LNG, "u1")
        pin2 = pin_engine.create_pin("Pin 2", "desc", "other", VALID_LAT, VALID_LNG - 0.1, "u2")

        pins = pin_engine.get_nearby_pins(lat=VALID_LAT, lng=VALID_LNG, radius=1)
        
        assert len(pins) == 2
        returned_ids = {p.pin_id for p in pins}
        assert {pin1.pin_id, pin2.pin_id} == returned_ids

    def test_get_nearby_pins_are_sorted_by_distance(self, pin_engine: PinEngine):
        """Tests that results are sorted from nearest to farthest."""
        # Create pins at various distances
        p_far = pin_engine.create_pin("Far", "desc", "other", VALID_LAT + 0.3, VALID_LNG, "u3")
        p_near = pin_engine.create_pin("Near", "desc", "other", VALID_LAT + 0.1, VALID_LNG, "u1")
        p_mid = pin_engine.create_pin("Mid", "desc", "other", VALID_LAT + 0.2, VALID_LNG, "u2")

        pins = pin_engine.get_nearby_pins(lat=VALID_LAT, lng=VALID_LNG, radius=1)
        
        assert len(pins) == 3
        assert pins[0].pin_id == p_near.pin_id
        assert pins[1].pin_id == p_mid.pin_id
        assert pins[2].pin_id == p_far.pin_id

    def test_get_nearby_pins_returns_empty_list_for_no_matches(self, pin_engine: PinEngine):
        """Tests that an empty list is returned when no pins match the query."""
        # Create a pin that is outside the search radius
        pin_engine.create_pin(
            "Far Pin", "desc", "other", VALID_LAT + 2, VALID_LNG, "u-far"
        )
        # Create an expired pin that is within the radius
        expired_pin = Pin(
            title="Expired Pin",
            description="desc",
            category="other",
            lat=VALID_LAT,
            lng=VALID_LNG,
            user_id="u-expired",
            expires_at=datetime.now(timezone.utc) - timedelta(hours=1)
        )
        pin_engine._storage.save_pin(expired_pin)

        pins = pin_engine.get_nearby_pins(lat=VALID_LAT, lng=VALID_LNG, radius=1)
        assert pins == []
