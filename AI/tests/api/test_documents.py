import pytest
from httpx import AsyncClient
from unittest.mock import patch, MagicMock, AsyncMock

@pytest.mark.asyncio
async def test_upload_document(async_client: AsyncClient, headers: dict):
    # Mock external services
    # ai_client is AsyncMock
    # Extract text is a method on DocumentService instance. We patch the class method.
    
    with patch("app.services.document_service.minio_client") as mock_minio, \
         patch("app.services.document_service.qdrant_client") as mock_qdrant, \
         patch("app.services.document_service.ai_client", new_callable=AsyncMock) as mock_ai, \
         patch("app.services.document_service.DocumentService._extract_text") as mock_extract:
         
        mock_minio.upload_file.return_value = "documents/test_upload.txt"
        mock_extract.return_value = "Extracted text content"
        mock_ai.get_embedding.return_value = [0.1] * 1024
        
        # Mocking file upload
        file_content = b"Content for testing document upload."
        files = {"file": ("test_upload.txt", file_content, "text/plain")}
        
        response = await async_client.post("/api/v1/documents/upload", headers=headers, files=files)
        
        assert response.status_code == 200
        data = response.json()
        assert data["filename"] == "test_upload.txt"
        assert "id" in data
        
        doc_id = data["id"]
        
        # List documents (DB Only)
        list_response = await async_client.get("/api/v1/documents/", headers=headers)
        assert list_response.status_code == 200
        
        # Delete document
        del_response = await async_client.delete(f"/api/v1/documents/{doc_id}", headers=headers)
        assert del_response.status_code == 200
