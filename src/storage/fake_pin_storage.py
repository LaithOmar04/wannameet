from datetime import datetime, UTC
from src.models.pin import Pin
from src.storage.pin_storage import PinStorage, StorageError
from typing import Dict

class FakePinStorage(PinStorage):
    def __init__(self, force_error: bool = False):
        self._force_error = force_error
        self._db: Dict[str, Pin] = {}
        self._id_counter: int = 1

    def save_pin(self, pin: Pin) -> Pin:
        if self._force_error:
            raise StorageError("Simulated database failure")

        new_id = str(self._id_counter)
        self._id_counter += 1

        saved_pin = Pin(
            pin_id=new_id,
            lat=pin.lat,
            lng=pin.lng,
            user_id=pin.user_id,
            title=pin.title,
            description=pin.description,
            category=pin.category,
            created_at=datetime.now(UTC),
            expires_at=pin.expires_at
        )

        self._db[saved_pin.pin_id] = saved_pin
        return saved_pin

    def get_all_pins(self) -> list[Pin]:
        if self._force_error:
            raise StorageError("Simulated database failure")
        return list(self._db.values())