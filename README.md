# Beep Engineering Assignment - Backend

A Python job feed and REST API built for the Beep Backend Engineering hiring assignment using 325 fictional job posts.

## Live Deployment

- Backend: https://beep-backend-assignment-1.onrender.com/
- Swagger: https://beep-backend-assignment-1.onrender.com/docs
- Search API: https://beep-backend-assignment-1.onrender.com/jobs?city=Pune&q=analyst

Hosted on Render Free. Initial requests after inactivity may be delayed.

## Bugs Fixed

- Case-sensitive city alias normalization.
- Incorrect minimum experience extraction.
- Case-sensitive duplicate job detection.

All original tests were preserved.

## Features

- City filtering and alias normalization
- Case-insensitive job title search
- Fresher eligibility filtering
- Duplicate removal
- Newest-first sorting
- REST API with Swagger documentation

## Tech Stack

Python 3.13, FastAPI, Uvicorn, Pytest, HTTPX and JSON.

## Local Setup

Create a virtual environment:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```cmd
python -m pip install -r requirements.txt
```

Start the server:

```cmd
python -m uvicorn main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Health check |
| GET | /jobs | Search jobs |
| GET | /docs | Swagger documentation |

## Query Parameters

| Parameter | Default | Description |
|---|---|---|
| city | None | Filter by city |
| q | None | Partial job title search |
| fresher_only | true | Filter fresher-eligible jobs |

## Example Requests

```text
GET /jobs?city=Pune&q=analyst
GET /jobs?city=Bangalore
GET /jobs?fresher_only=false
```

## Testing

```cmd
python -m pytest -q
```

Results:

- Original tests: 3 passed
- Additional tests: 11 passed
- Total: 14 passed, 0 failed, 1 warning

## Design Decisions

- Reused existing functions to avoid repeated logic.
- Used a set for efficient duplicate detection.
- Loaded the static dataset once at startup.
- Separated search logic from API handling.
- Avoided unnecessary databases and external services.

## Known Limitations

- The dataset is static and stored in memory.
- Dataset updates require an application restart.
- Date sorting assumes ISO-formatted dates.
- An HTTPX-related deprecation warning remains.
- Hidden evaluation tests have not been verified.

## AI Usage

ChatGPT assisted with implementation, debugging, test generation, documentation and interview preparation. The implementation was applied and tested locally.

## Author

Nihell S