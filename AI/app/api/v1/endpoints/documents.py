from typing import Annotated, List
from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.services.document_service import document_service
from app.schemas.document import DocumentResponse
from app.models.user import User
from app.api import deps

router = APIRouter()

@router.post("/upload", response_model=DocumentResponse)
async def upload_document(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: User = Depends(deps.get_current_active_user),
    file: UploadFile = File(...)
):
    """
    Upload a document (PDF, Docx, TXT), extract text, and index it into Vector DB.
    Only active users can upload.
    """
    # Optional: check if user is staff/admin if needed
    return await document_service.upload_and_process(db, file)

@router.get("/", response_model=List[DocumentResponse])
async def list_documents(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: User = Depends(deps.get_current_active_user)
):
    """
    List all uploaded documents.
    """
    return await document_service.get_all(db)

@router.delete("/{doc_id}")
async def delete_document(
    doc_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: User = Depends(deps.get_current_admin_user)
):
    """
    Delete document by ID. Only for Admin.
    """
    return await document_service.delete(db, doc_id)
