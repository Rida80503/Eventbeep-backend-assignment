# EventBeep – Backend Engineering Assignment

A Python-based job feed API built using **FastAPI**. The application provides job search and filtering by city, role, and experience level, with results sorted by posting date.

## Live Demo

- **API Base URL:** https://eventbeep-backend.onrender.com
- **API Documentation (Swagger):** https://eventbeep-backend.onrender.com/docs
- **GitHub Repository:** https://github.com/Rida80503/Eventbeep-backend-assignment

## Features

- Fixed city alias normalization with case-insensitive matching.
- Corrected minimum experience parsing.
- Removed duplicate job listings using company, title, and city.
- Search jobs by city and role keyword.
- Filter fresher-eligible jobs (default: enabled).
- Option to retrieve jobs across all experience levels.
- Sort results by posting date, newest first.
- REST API built with FastAPI.

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pytest
- JSON

## Project Structure

```text
Eventbeep-backend-assignment/
│
├── api/
│   ├── __init__.py
│   └── routes.py
│
├── data/
│   └── jobs.json
│
├── jobfeed/
│   ├── __init__.py
│   └── feed.py
│
├── tests/
│   └── test_feed.py
│
├── .gitignore
├── ISSUE.md
├── NOTES.md
├── README.md
├── check_search.py
├── main.py
└── requirements.txt
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Rida80503/Eventbeep-backend-assignment.git
cd Eventbeep-backend-assignment
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
uvicorn main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Open `http://127.0.0.1:8000/docs` to explore and test the API using Swagger UI.

## API Endpoints

### GET /jobs

Returns jobs based on the supplied query parameters.

| Parameter | Type | Default | Description |
|---|---|---|---|
| `city` | string | None | Filter jobs by city |
| `q` | string | None | Search within job titles |
| `fresher_only` | boolean | `true` | Filter fresher-eligible jobs |

### Example Requests

**Get the default fresher feed**

```http
GET /jobs
```

**Filter jobs by city**

```http
GET /jobs?city=Pune
```

**Search by role**

```http
GET /jobs?q=analyst
```

**Get jobs across all experience levels**

```http
GET /jobs?fresher_only=false
```

**Combine city and role filters**

```http
GET /jobs?city=Pune&q=analyst
```

The API returns a JSON array, with matching jobs sorted by `posted_on` in descending order.

## Running Tests

Run the existing test suite using:

```bash
python -m pytest -q
```

All 3 provided tests pass with the implemented fixes.

## Notes

See [NOTES.md](NOTES.md) for a summary of the original issues, fixes, implementation decisions, and discarded approaches.