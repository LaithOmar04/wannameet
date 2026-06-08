from fastapi import FastAPI, HTTPException
from src.api.schemas import CreatePinRequest, PinResponse, NearbyPinsResponse
from src.engine.pin_engine import PinEngine, PinEngineError
from src.storage.fake_pin_storage import FakePinStorage

app = FastAPI(title="Wannameet API")

pin_storage = FakePinStorage()
pin_engine = PinEngine(pin_storage)


def pin_to_response(pin):
    return PinResponse(
        pin_id=pin.pin_id,
        title=pin.title,
        description=pin.description,
        category=pin.category,
        lat=pin.lat,
        lng=pin.lng,
        user_id=pin.user_id,
        created_at=pin.created_at,
        expires_at=pin.expires_at,
    )


@app.get("/")
def root():
    return {"status": "ok", "message": "Wannameet API running"}


@app.post("/pins", response_model=PinResponse)
def create_pin(request: CreatePinRequest):
    try:
        pin = pin_engine.create_pin(
            title=request.title,
            description=request.description,
            category=request.category,
            lat=request.lat,
            lng=request.lng,
            user_id=request.user_id,
        )
        return pin_to_response(pin)
    except PinEngineError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/pins/nearby", response_model=NearbyPinsResponse)
def get_nearby_pins(lat: float, lng: float, radius: float):
    try:
        pins = pin_engine.get_nearby_pins(lat=lat, lng=lng, radius=radius)
        return NearbyPinsResponse(pins=[pin_to_response(pin) for pin in pins])
    except PinEngineError as e:
        raise HTTPException(status_code=400, detail=str(e))