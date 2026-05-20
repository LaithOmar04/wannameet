import pytest
from src.models.pin import Pin, InvalidPinError
from datetime import datetime

def test_valid_pin_is_created_successfully():
    lat = 10.0
    lng = 20.0
    user_id = "test_user_123"
    pin = Pin(lat=lat, lng=lng, user_id=user_id)

    assert pin.lat == lat
    assert pin.lng == lng
    assert pin.user_id == user_id
    assert pin.pin_id is None
    assert pin.created_at is None

def test_pin_raises_error_when_lat_is_none():
    with pytest.raises(InvalidPinError, match="lat/lng cannot be None"):
        Pin(lat=None, lng=20.0, user_id="abc")

def test_pin_raises_error_when_lng_is_none():
    with pytest.raises(InvalidPinError, match="lat/lng cannot be None"):
        Pin(lat=10.0, lng=None, user_id="abc")

def test_pin_raises_error_for_out_of_range_lat():
    with pytest.raises(InvalidPinError, match="lat out of range"):
        Pin(lat=91.0, lng=20.0, user_id="abc")
    with pytest.raises(InvalidPinError, match="lat out of range"):
        Pin(lat=-91.0, lng=20.0, user_id="abc")

def test_pin_raises_error_for_out_of_range_lng():
    with pytest.raises(InvalidPinError, match="lng out of range"):
        Pin(lat=10.0, lng=181.0, user_id="abc")
    with pytest.raises(InvalidPinError, match="lng out of range"):
        Pin(lat=10.0, lng=-181.0, user_id="abc")

def test_pin_raises_error_when_user_id_is_none():
    with pytest.raises(InvalidPinError, match="user_id cannot be empty"):
        Pin(lat=10.0, lng=20.0, user_id=None)

def test_pin_raises_error_when_user_id_is_empty_string():
    with pytest.raises(InvalidPinError, match="user_id cannot be empty"):
        Pin(lat=10.0, lng=20.0, user_id="")

def test_pin_allows_optional_id_and_created_at():
    lat = 10.0
    lng = 20.0
    user_id = "test_user_123"
    pin_id = "some_id"
    created_at_dt = datetime.now()
    
    # Test with explicit None for id and created_at
    pin_default = Pin(lat=lat, lng=lng, user_id=user_id, pin_id=None, created_at=None)
    assert pin_default.pin_id is None
    assert pin_default.created_at is None

    # Test with actual values for id and created_at
    pin_with_values = Pin(lat=lat, lng=lng, user_id=user_id, pin_id=pin_id, created_at=created_at_dt)
    assert pin_with_values.pin_id == pin_id
    assert pin_with_values.created_at == created_at_dt