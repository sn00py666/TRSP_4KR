from fastapi.testclient import TestClient

import main

client = TestClient(main.app)


def setup_function() -> None:
    main.db.clear()
    main.next_id = 1


def test_create_user() -> None:
    response = client.post("/users", json={"username": "mira", "age": 19})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "username": "mira", "age": 19}


def test_get_user_success() -> None:
    create = client.post("/users", json={"username": "ivan", "age": 22})
    user_id = create.json()["id"]
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["username"] == "ivan"


def test_get_user_not_found() -> None:
    response = client.get("/users/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_delete_user_success() -> None:
    create = client.post("/users", json={"username": "anna", "age": 20})
    user_id = create.json()["id"]
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 204


def test_delete_user_not_found() -> None:
    response = client.delete("/users/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}
