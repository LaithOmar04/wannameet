from datetime import datetime, timedelta, UTC
from math import sqrt
from models.pin import Pin, InvalidPinError
from storage.pin_storage import PinStorage

MAX_TITLE_LENGTH = 50
MAX_DESCRIPTION_LENGTH = 100
DEFAULT_PIN_LIFETIME_HOURS = 1
ALLOWED_CATEGORIES = {"sports", "study", "food", "gaming", "music", "other"}
MAX_SEARCH_RADIUS_KM = 2

class PinEngineError(Exception):
    pass

# TODO: ADD DOCSTRINGS FOR ALL FUNCTIONS, AS OUTLINED IN LAB 8!!!!!
class PinEngine:
    def __init__(self, storage: PinStorage):
        self._storage = storage

    def create_pin(
        self,
        title: str,
        description: str,
        category: str,
        lat: float,
        lng: float,
        user_id: str
    ) -> Pin:
        # 1. Validate inputs
        if not title or not title.strip():
            raise PinEngineError("title must not be None or empty")
        if len(title) > MAX_TITLE_LENGTH:
            raise PinEngineError(f"title max length = {MAX_TITLE_LENGTH} characters")

        if not description or not description.strip():
            raise PinEngineError("description must not be None or empty")
        if len(description) > MAX_DESCRIPTION_LENGTH:
            raise PinEngineError(f"description max length = {MAX_DESCRIPTION_LENGTH} characters")

        if category not in ALLOWED_CATEGORIES:
            raise PinEngineError(f"invalid category '{category}'. allowed are: {', '.join(sorted(ALLOWED_CATEGORIES))}")

        # 2. Expiration logic (using timezone-aware UTC)
        expires_at = datetime.now(UTC) + timedelta(hours=DEFAULT_PIN_LIFETIME_HOURS)

        # 3. Construct a Pin object
        try:
            pin = Pin(
                title=title.strip(),
                description=description.strip(),
                category=category,
                lat=lat,
                lng=lng,
                user_id=user_id,
                expires_at=expires_at
            )
        except InvalidPinError as e:
            raise PinEngineError(f"Invalid pin data: {e}") from e

        # 4. Save pin
        try:
            saved_pin = self._storage.save_pin(pin)
        except Exception as e:
            raise PinEngineError(f"Failed to save pin: {e}") from e

        # 5. Return the saved Pin
        return saved_pin

    def _is_pin_expired(self, pin: Pin) -> bool:
        # Checks if a pin is expired.
        return pin.expires_at is not None and pin.expires_at <= datetime.now(UTC)

    def _calculate_distance(self, pin: Pin, lat: float, lng: float) -> float:
        # Calculates Euclidean distance between a pin and a coordinate.
        return sqrt((pin.lat - lat)**2 + (pin.lng - lng)**2)

    def get_nearby_pins(
        self,
        lat: float,
        lng: float,
        radius: float
    ) -> list[Pin]:
        # 1. Validate inputs
        if lat is None or lng is None:
            raise PinEngineError("lat and lng cannot be None")
        if not (-90 <= lat <= 90):
            raise PinEngineError(f"latitude must be within [-90, 90], but was {lat}")
        if not (-180 <= lng <= 180):
            raise PinEngineError(f"longitude must be within [-180, 180], but was {lng}")
        if radius <= 0:
            raise PinEngineError("radius must be > 0")
        if radius > MAX_SEARCH_RADIUS_KM:
            raise PinEngineError(f"radius must be <= {MAX_SEARCH_RADIUS_KM}")

        # 2. Retrieve all pins
        all_pins = self._storage.get_all_pins()

        # 3. Filter for active pins and calculate distance
        pins_with_distance = []
        for pin in all_pins:
            if not self._is_pin_expired(pin):
                distance = self._calculate_distance(pin, lat, lng)
                if distance <= radius:
                    pins_with_distance.append((pin, distance))
        
        # 4. Sort results by distance
        pins_with_distance.sort(key=lambda item: item[1])

        # 5. Return sorted list of pins
        return [item[0] for item in pins_with_distance]
