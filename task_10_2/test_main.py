from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_create_user_success() -> None:
    payload = {
        "username": "alex",
        "age": 23,
        "email": "alex@example.com",
        "password": "strongpass",
    }
    response = client.post("/users", json=payload)
    assert response.status_code == 200
    assert response.json()["message"] == "User created"


def test_create_user_validation_error() -> None:
    payload = {
        "username": "alex",
        "age": 16,
        "email": "not-email",
        "password": "123",
    }
    response = client.post("/users", json=payload)
    assert response.status_code == 422
    assert response.json()["message"] == "Validation error"
    assert len(response.json()["errors"]) >= 1
