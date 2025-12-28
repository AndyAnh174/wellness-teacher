import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_login(async_client: AsyncClient):
    response = await async_client.post(
        "/api/v1/auth/login",
        data={"username": "admin@example.com", "password": "admin"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

@pytest.mark.asyncio
async def test_login_fail(async_client: AsyncClient):
    response = await async_client.post(
        "/api/v1/auth/login",
        data={"username": "admin@example.com", "password": "wrongpassword"}
    )
    assert response.status_code == 400
