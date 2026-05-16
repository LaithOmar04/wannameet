# FUNCTIONALITY.md

## Purpose
Define what the system should do, i.e., functionalities.

## Functionality 1: Member Registration
- Input:
  - Free-text or form submission containing user information (e.g., name, email, password, university affiliation)
- Output:
  - Submission result message (`success`, `exists`, or `validation error`)
- Success:
  - All required fields are valid and a new user account is successfully created and stored in the database
- Failure/Edge Cases:
  - Missing required field(s) -> return `incomplete` with missing field list
  - Duplicate email -> return `exists`
  - Invalid formats -> return `validation error`
  - Weak password (does not meet requirements) -> return `validation error`

### Functionality 2: Nearby Pin Discovery (Map View)
- Input:
  - User GPS location (latitude, longitude) and optional radius parameter
- Output:
  - List of active pins within the specified radius, displayed on a map interface
- Success:
  - System retrieves and displays all active, non-expired pins within the defined geographic radius
- Failure/Edge Cases:
  - No pins in area -> return empty map with “no activity nearby” message
  - Location services disabled -> prompt user to enable location access
  - Invalid or missing location data -> return error and prevent map loading
  - High density of pins -> cluster or limit visible pins to avoid clutter

### Functionality 3: Pin Creation
- Input:
  - Form submission including post description, category (optional), and timestamp/location data
- Output:
  - Confirmation message and creation of a new pin visible on the map
- Success:
  - Pin is successfully created, stored in the database, and becomes visible to nearby users
- Failure/Edge Cases:
  - Empty or invalid description -> return validation error
  - User location unavailable -> prevent pin creation and prompt for location access
  - Excessive posting (spam) -> rate limit and return error
  - System failure during save -> return failure message and retry option

### Functionality 4: User Messaging System
- Input:
  - Message content and recipient user ID (taken from a selected pin/post)
- Output:
  - Message delivery status and updated conversation thread
- Success:
  - Message is successfully sent, stored, and visible to both sender and recipient in real time
- Failure/Edge Cases:
  - Empty message -> return validation error
  - Recipient unavailable or deleted -> return delivery failure
  - Blocked user -> prevent message sending and notify sender
  - Network failure -> queue or retry message delivery