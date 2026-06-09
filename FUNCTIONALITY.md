# FUNCTIONALITY.md

## Purpose

Define what the system should do, i.e., functionalities.

## Functionality 1: View Nearby Activity Pins

* Input:

  * User opens the map screen
  * Current map center coordinates (latitude, longitude)
* Output:

  * List of nearby, non-expired pins displayed as markers on the map
* Success:

  * All non-expired pins within the search radius of the current map center are retrieved and displayed on the map
* Failure/Edge Cases:

  * No pins in area -> display empty map with no markers
  * Invalid map center coordinates -> return error and prevent query
  * Backend unavailable -> display error message
  * Pin retrieval failure -> display error message and preserve current map state

### Functionality 2: Refresh Nearby Pins

* Input:

  * User presses the refresh button
* Output:

  * Updated list of nearby pins displayed on the map
* Success:

  * System reloads nearby pins using the current map center coordinates and updates displayed markers
* Failure/Edge Cases:

  * Backend unavailable -> display error message
  * Network request fails -> display error message and preserve current markers
  * No nearby pins found -> display empty map with no markers
  * Refresh request already in progress -> ignore duplicate refresh request

### Functionality 3: Pin Creation

* Input:

  * Form submission including:

    * Title
    * Description
    * Category
  * Current map center coordinates
* Output:

  * Confirmation of pin creation and display of the new pin on the map
* Success:

  * Pin passes validation, is successfully stored, and immediately appears on the map
* Failure/Edge Cases:

  * Empty title -> return validation error
  * Empty description -> return validation error
  * Invalid category -> return validation error
  * Title exceeds maximum length -> return validation error
  * Description exceeds maximum length -> return validation error
  * Backend storage failure -> display error message and do not create pin
  * Network failure -> display error message and do not create pin

### Functionality 4: Pin Detail Viewing

* Input:

  * User taps an existing pin marker
* Output:

  * Popup displaying title, description, category, and time since creation
* Success:

  * Selected pin information is displayed in a custom popup overlay
* Failure/Edge Cases:

  * Missing timestamp -> display "Created time unknown"
  * Missing pin fields -> display available information and omit unavailable fields
  * User closes popup -> popup disappears and map remains usable

### Functionality 5: Discover Pins by Map Navigation

* Input:

  * User pans or zooms the map
  * User presses refresh
* Output:

  * Nearby pins corresponding to the currently viewed area
* Success:

  * System uses the current map center coordinates when querying nearby pins
  * Displayed pins correspond to the area currently being viewed
* Failure/Edge Cases:

  * Map center unavailable -> return error and prevent query
  * Query returns no pins -> display empty map with no markers
  * Backend query failure -> display error message and preserve current markers