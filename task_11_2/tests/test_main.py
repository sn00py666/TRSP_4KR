import pytest
from faker import Faker
from httpx import ASGITransport, AsyncClient

import main

fake = Faker()


@pytest.fixture(autouse=True)
def clean_state() -> None:
    main.reset_state()


@pytest.fixture
async def client():
    transport = ASGITransport(app=main.app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


@pytest.mark.asyncio
async def test_create_user(client: AsyncClient) -> None:
    payload = {"username": fake.user_name(), "age": fake.random_int(min=18, max=80)}
    response = await client.post("/users", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["username"] == payload["username"]
    assert body["age"] == payload["age"]


@pytest.mark.asyncio
async def test_get_existing_user(client: AsyncClient) -> None:
    payload = {"username": fake.user_name(), "age": 25}
    create = await client.post("/users", json=payload)
    user_id = create.json()["id"]
    response = await client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["id"] == user_id


@pytest.mark.asyncio
async def test_get_missing_user(client: AsyncClient) -> None:
    response = await client.get("/users/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


@pytest.mark.asyncio
async def test_delete_existing_user(client: AsyncClient) -> None:
    payload = {"username": fake.user_name(), "age": 30}
    create = await client.post("/users", json=payload)
    user_id = create.json()["id"]
    response = await client.delete(f"/users/{user_id}")
    assert response.status_code == 204


@pytest.mark.asyncio
async def test_delete_same_user_twice(client: AsyncClient) -> None:
    payload = {"username": fake.user_name(), "age": 19}
    create = await client.post("/users", json=payload)
    user_id = create.json()["id"]
    first = await client.delete(f"/users/{user_id}")
    second = await client.delete(f"/users/{user_id}")
    assert first.status_code == 204
    assert second.status_code == 404
    assert second.json() == {"detail": "User not found"}
