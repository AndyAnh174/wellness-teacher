import pytest
from httpx import AsyncClient
from unittest.mock import MagicMock, patch, AsyncMock
from app.schemas.chat import ChatResponse, Source

@pytest.mark.asyncio
async def test_chat(async_client: AsyncClient, headers: dict):
    # Mock ChatService dependencies
    with patch("app.services.chat_service.qdrant_client") as mock_qdrant, \
         patch("app.services.chat_service.ai_client", new_callable=AsyncMock) as mock_ai:
        
        # Mock Qdrant search result
        mock_scored_point = MagicMock()
        mock_scored_point.payload = {"content": "Test content", "filename": "test.pdf", "page": 1}
        mock_qdrant.search.return_value = [mock_scored_point]
        
        # Mock AI Client response
        # chat method is async
        mock_ai.chat = AsyncMock(return_value={"message": {"content": "This is a mocked answer."}})
        mock_ai.get_embedding = AsyncMock(return_value=[0.1] * 1024)
        
        payload = {
            "message": "Hello AI",
            "history": []
        }
        response = await async_client.post("/api/v1/chat/", headers=headers, json=payload)
        
        assert response.status_code == 200
        data = response.json()
        assert data["answer"] == "This is a mocked answer."
        assert len(data["sources"]) == 1
        assert data["sources"][0]["filename"] == "test.pdf"
