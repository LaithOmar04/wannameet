from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CreatePinRequest(BaseModel):
    title: str
    description: str
    category: str
    lat: float
    lng: float
    user_id: str

class PinResponse(BaseModel):
    pin_id: Optional[str]
    title: str
    description: str
    category: str
    lat: float
    lng: float
    user_id: str
    created_at: Optional[datetime]
    expires_at: Optional[datetime]

class NearbyPinsResponse(BaseModel):
    pins: list[PinResponse]