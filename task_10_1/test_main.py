from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_custom_exception_a() -> None:
    response = client.get("/check/0")
    assert response.status_code == 400
    assert response.json() == {"error": "Value must be positive", "code": 400}


def test_custom_exception_b() -> None:
    response = client.get("/items/99")
    assert response.status_code == 404
    assert response.json() == {"error": "Item not found", "code": 404}
