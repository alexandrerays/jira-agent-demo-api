import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app import customers


@pytest.fixture(autouse=True)
def reset_db():
    customers.customers_db.clear()
    customers._next_id = 1


@pytest.mark.asyncio
async def test_create_customer():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/customers/", json={"name": "Alice", "email": "alice@example.com"})
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Alice"
    assert data["email"] == "alice@example.com"


@pytest.mark.asyncio
async def test_list_customers():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        await client.post("/customers/", json={"name": "Alice", "email": "alice@example.com"})
        response = await client.get("/customers/")
    assert response.status_code == 200
    assert len(response.json()) == 1


@pytest.mark.asyncio
async def test_get_customer_not_found():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/customers/999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_customer():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        await client.post("/customers/", json={"name": "Alice", "email": "alice@example.com"})
        response = await client.delete("/customers/1")
    assert response.status_code == 204


@pytest.mark.asyncio
async def test_get_customer():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        await client.post("/customers/", json={"name": "Alice", "email": "alice@example.com"})
        response = await client.get("/customers/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "Alice", "email": "alice@example.com"}


@pytest.mark.asyncio
async def test_delete_customer_not_found():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.delete("/customers/999")
    assert response.status_code == 404
