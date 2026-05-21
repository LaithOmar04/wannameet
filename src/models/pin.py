from dataclasses import dataclass
from datetime import datetime
from typing import Optional

class InvalidPinError(Exception):
    pass

@dataclass
class Pin:
    lat: float
    lng: float
    user_id: str
    title: str
    description: str
    category: str
    pin_id: Optional[str] = None
    created_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None

    def __post_init__(self):
        if self.lat is None or self.lng is None:
            raise InvalidPinError("lat/lng cannot be None")

        if not (-90 <= self.lat <= 90):
            raise InvalidPinError("lat out of range")

        if not (-180 <= self.lng <= 180):
            raise InvalidPinError("lng out of range")

        if not self.user_id:
            raise InvalidPinError("user_id cannot be empty")
        
        if not self.title:
            raise InvalidPinError("title cannot be empty or None")

        if not self.description:
            raise InvalidPinError("description cannot be empty or None")
        
        if not self.category:
            raise InvalidPinError("category cannot be empty or None")
