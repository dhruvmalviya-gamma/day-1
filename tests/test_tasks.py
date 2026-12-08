import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db
from app.config import settings


TEST_DATABASE_URL = "sqlite://"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client():
    Base.metadata.create_all(bind=test_engine)

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)


def auth_headers():
    return {
        "Authorization": f"Bearer {settings.api_token}"
    }


def test_health_check(client):
    response = client.get("/api/v1/health")

    assert response.status_code == 200


def test_create_task(client):
    response = client.post(
        "/api/v1/tasks",
        json={
            "title": "Learn Pytest",
            "description": "Write automated API tests"
        },
        headers=auth_headers()
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Learn Pytest"


def test_get_tasks_without_auth(client):
    response = client.get("/api/v1/tasks")

    assert response.status_code == 403


def test_create_task_invalid_data(client):
    response = client.post(
        "/api/v1/tasks",
        json={"title": "AB"},
        headers=auth_headers()
    )

    assert response.status_code == 422