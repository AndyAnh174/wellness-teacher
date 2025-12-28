import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_read_users_me(async_client: AsyncClient, headers: dict):
    response = await async_client.get("/api/v1/users/me", headers=headers)
    assert response.status_code == 200
    assert response.json()["email"] == "admin@example.com"

@pytest.mark.asyncio
async def test_read_users_admin(async_client: AsyncClient, headers: dict):
    response = await async_client.get("/api/v1/users/", headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1
