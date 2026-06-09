# CONTRACT.md

## Purpose

Use this file to map each functionality to component ownership and explicit interfaces.

### Functionality 1: View Nearby Activity Pins

* `interface`: Request nearby pins when the map screen opens and display returned pins as map markers
* `engine`: Validate coordinates and radius, filter expired pins, determine which pins are within the search radius, and sort results by distance
* `storage`: Retrieve stored pins for engine processing

`interface -> engine`

* `get_nearby_pins(lat: float, lng: float, radius: float) -> response_payload`
* Success: `{"status": "success", "pins": [ { "pin_id": "...", "title": "...", "description": "...", "category": "...", "lat": ..., "lng": ... } ]}`
* Failure: `{"status": "invalid", "message": "invalid coordinates"}`
* Failure: `{"status": "invalid", "message": "invalid radius"}`
* Failure: `{"status": "error", "message": "failed to retrieve pins"}`

`engine -> storage`

* `get_all_pins() -> response_payload`
* Success: `{"status": "success", "pins": [ ... ]}`
* Failure: `{"status": "error", "message": "storage failure"}`

### Functionality 2: Refresh Nearby Pins

* `interface`: Allow user to manually refresh nearby pins using the current map center
* `engine`: Re-run nearby pin discovery using the latest map center coordinates
* `storage`: Retrieve stored pins for engine processing

`interface -> engine`

* `refresh_nearby_pins(lat: float, lng: float, radius: float) -> response_payload`
* Success: `{"status": "success", "pins": [ ... ]}`
* Failure: `{"status": "invalid", "message": "invalid coordinates"}`
* Failure: `{"status": "error", "message": "failed to retrieve pins"}`

`engine -> storage`

* `get_all_pins() -> response_payload`
* Success: `{"status": "success", "pins": [ ... ]}`
* Failure: `{"status": "error", "message": "storage failure"}`

### Functionality 3: Pin Creation

* `interface`: Collect title, description, and category from the user and submit a pin creation request
* `engine`: Validate input, enforce business rules, assign expiration time, create pin object, and coordinate persistence
* `storage`: Persist pin data and assign storage-managed identifiers

`interface -> engine`

* `create_pin(title: str, description: str, category: str, lat: float, lng: float, user_id: str) -> response_payload`
* Success: `{"status": "success", "data": {"title": "...", "description": "...", "category": "...", "lat": ..., "lng": ...}}`
* Failure: `{"status": "invalid", "message": "empty title"}`
* Failure: `{"status": "invalid", "message": "empty description"}`
* Failure: `{"status": "invalid", "message": "invalid category"}`
* Failure: `{"status": "invalid", "message": "title exceeds maximum length"}`
* Failure: `{"status": "invalid", "message": "description exceeds maximum length"}`

`engine -> storage`

* `save_pin(pin: Pin) -> response_payload`
* Success: `{"status": "success", "pin_id": "..."}`
* Failure: `{"status": "error", "message": "storage failure"}`

### Functionality 4: Pin Detail Viewing

* `interface`: Display details for a selected pin in a popup when a marker is tapped
* `engine`: Format pin metadata for presentation (e.g., convert timestamp to time-since-created text)
* `storage`: No responsibility; pin details are obtained from already-loaded pin data

`interface -> engine`

* `format_time_ago(created_at: datetime) -> response_payload`
* Success: `{"status": "success", "display_text": "Created 15 min ago"}`
* Failure: `{"status": "invalid", "message": "invalid timestamp"}`
* Failure: `{"status": "invalid", "message": "missing timestamp"}`

`engine -> storage`

* No storage interaction required

### Functionality 5: Discover Pins by Map Navigation

* `interface`: Track the current map center as the user pans or zooms the map and use it for future nearby-pin queries
* `engine`: Validate updated coordinates and prepare future nearby-pin searches
* `storage`: No direct responsibility until a nearby-pin query is requested

`interface -> engine`

* `update_map_center(lat: float, lng: float) -> response_payload`
* Success: `{"status": "success", "lat": ..., "lng": ...}`
* Failure: `{"status": "invalid", "message": "invalid coordinates"}`

`engine -> storage`

* No storage interaction required
