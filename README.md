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

## Demo Video

The demo video is located at the following hyperlink:
[Demo Link](https://drive.google.com/file/d/1M0k_rvlszrIPnoJcp-DB1VvV-EpBMVoj/view?usp=sharing)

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

## Setup and Execution Instructions

### Prerequisites

Install the following software before running the project:

- Python 3.11+
- Node.js 20+
- npm
- Expo CLI
- Android Studio (for Android emulator support)
- Git

### Clone the Repository

```bash
git clone <repository-url>
cd <repository-name>
```

### Backend Setup

Create and activate a Python virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
fastapi dev src/api/main.py --host 0.0.0.0 --port 8000
```

### Frontend Setup

Navigate to the frontend directory:

```bash
cd mobile
```

Install frontend dependencies:

```bash
npm install
```

Create a `.env` file in the project root containing:

```text
GOOGLE_MAPS_ANDROID_API_KEY=<your-google-maps-api-key>
EXPO_PUBLIC_API_URL=http://<your-local-ip>:8000
```

### Running the Application

Start the Expo development server:

```bash
npx expo start
```

Then:

1. Start the FastAPI backend.
2. Start the Expo development server.
3. Open the application using:
   - Android Emulator, or
   - Expo Go on an Android device.
      - Note: Not all of the app's functions will work on Expo Go.
4. Verify that the map loads successfully.
5. Create a pin and confirm it appears on the map.
6. Refresh nearby pins and verify pin retrieval functionality.