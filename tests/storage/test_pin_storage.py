import pytest
from src.models.pin import Pin
from src.storage.fake_pin_storage import FakePinStorage
from src.storage.pin_storage import StorageError

def test_save_valid_pin_returns_pin_with_generated_id():
    storage = FakePinStorage()
    pin = Pin(lat=34.56, lng=78.90, user_id="user-123")
    
    saved_pin = storage.save_pin(pin)
    
    assert saved_pin.pin_id is not None
    assert saved_pin.created_at is not None
    assert saved_pin.lat == pin.lat
    assert saved_pin.lng == pin.lng
    assert saved_pin.user_id == pin.user_id
    assert saved_pin is not pin

def test_save_pin_increments_id_each_time():
    storage = FakePinStorage()
    pin1 = Pin(lat=34.56, lng=78.90, user_id="user-123")
    pin2 = Pin(lat=12.34, lng=56.78, user_id="user-456")
    
    saved_pin1 = storage.save_pin(pin1)
    saved_pin2 = storage.save_pin(pin2)
    
    assert saved_pin1.pin_id == "1"
    assert saved_pin2.pin_id == "2"

def test_save_pin_raises_storage_error_when_force_error_is_true():
    storage = FakePinStorage(force_error=True)
    pin = Pin(lat=34.56, lng=78.90, user_id="user-123")
    
    with pytest.raises(StorageError):
        storage.save_pin(pin)

def test_saved_pin_is_stored_in_internal_db():
    storage = FakePinStorage()
    pin = Pin(lat=34.56, lng=78.90, user_id="user-123")
    
    saved_pin = storage.save_pin(pin)
    
    assert saved_pin.pin_id in storage._db
    assert storage._db[saved_pin.pin_id] == saved_pin

def test_save_pin_does_not_mutate_input_pin():
    storage = FakePinStorage()
    pin = Pin(lat=34.56, lng=78.90, user_id="user-123")
    
    storage.save_pin(pin)
    
    assert pin.pin_id is None
    assert pin.created_at is None