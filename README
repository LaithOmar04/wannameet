# Wannameet

## Overview

Wannameet is a location-based meetup app designed for university students who are looking to hang out with others. Wannameet allows users to create activity pins on a map and discover nearby activities created by other users. Users can create pins containing a title, description, and category, then browse and interact with nearby pins through a mobile map interface.

The project follows a layered architecture consisting of:

* **Interface Layer** (React Native + Expo frontend)
* **Engine Layer** (business logic and validation)
* **Storage Layer** (data persistence abstraction)

---

## Project Structure

### Backend Source Code

Backend source code is located in:

```text
src/
```

Key backend components include:

* Models (`src/models`)
* Engine layer (`src/engine`)
* Storage layer (`src/storage`)
* FastAPI endpoints (`src/api`)

### Frontend Source Code

Frontend source code is located in:

```text
mobile/
```

Key frontend components include:

* Screens (`mobile/screens`)
* Components (`mobile/components`)
* Services (`mobile/services`)
* Types (`mobile/types`)

### Test Directory

All automated tests are located in:

```text
tests/
```

Tests include:

* Model tests
* Storage tests
* Engine tests

---

## Documentation

### Requirement Specification

The requirements specification is located at:

```text
FUNCTIONALITY.md
```

This document defines the system's functional requirements, expected inputs and outputs, success conditions, and failure/edge cases.

### Design Document

The design document is located at:

```text
CONTRACT.md
```

This document defines component ownership and contracts between the interface, engine, and storage layers.

---

## Current Features

* View nearby activity pins on a map
* Create new activity pins
* Refresh nearby pin results
* View pin details
* Discover pins by navigating the map
* FastAPI backend integration
* React Native mobile interface
* Automated unit testing for core backend functionality

---

## Technology Stack

### Frontend

* React Native
* Expo
* TypeScript
* React Native Maps

### Backend

* Python
* FastAPI

### Testing

* Pytest

### Storage

* Storage abstraction layer with in-memory implementation for development and testing

---

## Running the Project

### Backend

From the project root:

```bash
fastapi dev src/api/main.py --host 0.0.0.0 --port 8000
```

### Frontend

From the `mobile/` directory:

```bash
npx expo start
```