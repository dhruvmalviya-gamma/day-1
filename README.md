# Task Management REST API

A backend Task Management REST API built using Python, FastAPI, SQLAlchemy and SQLite.

## Features

- RESTful CRUD operations
- API versioning (`/api/v1`)
- Pydantic request validation
- SQLAlchemy ORM integration
- Bearer token authentication
- Environment-based configuration
- HTTP status code handling
- Automated tests using Pytest
- Interactive Swagger documentation

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- Postman

## Project Structure

```text
app/
  main.py
  database.py
  models.py
  config.py
  routes/
  schemas/
  services/
  dependencies/
tests/
```

## Installation

```bash
git clone https://github.com/dhruvmalviya-gamma/day-1.git
cd task-management-api

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
```

Generate a secure API token and configure it in `.env`.

## Run Application

```bash
uvicorn app.main:app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

## Run Tests

```bash
pytest -v
```

## Authentication

Task endpoints require a Bearer token.

```http
Authorization: Bearer YOUR_API_TOKEN
```

The health endpoint is public.

## API Endpoints

| Method | Endpoint           | Description  |
| ------ | ------------------ | ------------ |
| GET    | /api/v1/health     | Health check |
| POST   | /api/v1/tasks      | Create task  |
| GET    | /api/v1/tasks      | Get tasks    |
| GET    | /api/v1/tasks/{id} | Get task     |
| PUT    | /api/v1/tasks/{id} | Replace task |
| PATCH  | /api/v1/tasks/{id} | Update task  |
| DELETE | /api/v1/tasks/{id} | Delete task  |

## Security Notes

This project uses a shared Bearer token for demonstration purposes. It is not a complete multi-user authentication system.

