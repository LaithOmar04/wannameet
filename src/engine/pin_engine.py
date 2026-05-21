from datetime import datetime, timedelta, UTC
from models.pin import Pin, InvalidPinError
from storage.pin_storage import PinStorage

MAX_TITLE_LENGTH = 100
MAX_DESCRIPTION_LENGTH = 500
DEFAULT_PIN_LIFETIME_HOURS = 1
ALLOWED_CATEGORIES = {"sports", "study", "food", "gaming", "music", "other"}

class PinEngineError(Exception):
    pass

class PinEngine:
    def __init__(self, storage: PinStorage):
        self._storage = storage  # Renamed to _storage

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
            saved_pin = self._storage.save_pin(pin) # Updated to _storage
        except Exception as e:
            raise PinEngineError(f"Failed to save pin: {e}") from e

        # 5. Return the saved Pin
        return saved_pin
