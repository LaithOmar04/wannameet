from models.pin import Pin

class StorageError(Exception):
    pass

class PinStorage:
    def save_pin(self, pin: Pin) -> Pin:
        raise NotImplementedError