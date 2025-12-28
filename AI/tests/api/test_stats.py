import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_stats(async_client: AsyncClient, headers: dict):
    response = await async_client.get("/api/v1/stats/", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "total_users" in data
    assert "total_documents" in data
    assert "active_users" in data
