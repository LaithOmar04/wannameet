# CONTRACT.md (Short Teaching Template)

## Purpose
Use this file to map each functionality to component ownership and explicit interfaces.

### Functionality 1: Member Registration
- `interface`: Collect user input (name, email, password, university) and display registration result message
- `engine`: Validate required fields, enforce format rules (email/password), normalize input, and execute  registration flow
- `storage`: Check duplicate email + save new user record

`interface -> engine`
- `parse_registration(raw_input: {"name": str, "email": str, "password": str, "university": str}) -> response_payload`
- Success: `{"status": "success", "data": {"name": "...", "email": "...", "password": "...", "university": "..."}}`
- Failure: `{"status": "incomplete", "missing": ["email"]}`
- Failure: `{"status": "invalid", "errors": ["invalid email format", "weak password"]}`

`engine -> storage`
- `save_user(user_data: user_record) -> response_payload`
- Success: `{"status": "success", "user_id": "user_123"}`
- Failure: `{"status": "exists", "message": "duplicate email"}`
- Failure: `{"status": "error", "message": "database failure"}`

### Functionality 2: Nearby Pin Discovery (Map View)
- `interface`: Request pins based on user location and display them on the map
- `engine`: Validate location input, compute geographic bounds (radius), and filter active (non-expired) pins
- `storage`: Retrieve pins based on geographic query and expiration constraints

`interface -> engine`
- `get_nearby_pins(location: {"lat": float, "lng": float}, radius: float) -> response_payload`
- Success: `{"status": "success", "pins": [ { "id": "...", "lat": ..., "lng": ..., "title": "...",description": "...", "category": "..."} ]}`
- Failure: `{"status": "invalid", "message": "missing or invalid location"}`

`engine -> storage`
- `query_pins(lat: float, lng: float, radius: float) -> response_payload`
- Success: `{"status": "success", "pins": [ ... ]}`
- Failure: `{"status": "empty", "message": "no pins found"}`
- Failure: `{"status": "error", "message": "query failure"}`

### Functionality 3: Pin Creation
- `interface`: Collect post details (title, description, category) and trigger pin creation, then display confirmation
- `engine`: Validate post content, enforce rules, attach timestamp, and approximate location
- `storage`: Persist pin data and ensure it is stored with expiration metadata

`interface -> engine`
- `create_pin(raw_input: {"title": str, "description": str, "category": str}, user_id: str) -> response_payload`

- Success: `{"status": "success", "data": {"title": "...", "description": "...", "category": "..."}}`
- Failure: `{"status": "invalid", "errors": ["empty description"]}`
- Failure: `{"status": "blocked", "message": "rate limit exceeded"}`

`engine -> storage`
- `save_pin(pin_data: pin_record) -> response_payload`
- Success: `{"status": "success", "pin_id": "..."}`
- Failure: `{"status": "error", "message": "database failure"}`

### Functionality 4: User Messaging System
- `interface`: Allow user to send/view messages within a conversation UI and display delivery status
- `engine`: Validate message content, enforce messaging permissions (e.g., not blocked), and execute message delivery
- `storage`: Persist messages and retrieve conversation history

`interface -> engine`
- `send_message(sender_id: str, recipient_id: str, content: str) -> response_payload`
- Success: `{"status": "success", "data": {"message": "..."}}`
- Failure: `{"status": "invalid", "message": "empty message"}`
- Failure: `{"status": "blocked", "message": "user is blocked"}`

`engine -> storage`
- `store_message(message_record: {"sender_id": str, "recipient_id": str, "content": str, "timestamp": str}) -> response_payload`
- Success: `{"status": "success", "message_id": "..."}`
- Failure: `{"status": "error", "message": "storage failure"}`