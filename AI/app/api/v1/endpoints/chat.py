from typing import Annotated
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.services.chat_service import chat_service
from app.schemas.chat import ChatRequest, ChatResponse
from app.models.user import User
from app.api import deps

router = APIRouter()

@router.post("/", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: User = Depends(deps.get_current_active_user)
):
    """
    Chat with the AI Agent.
    Requires Authentication.
    Uses RAG to find context from documents.
    """
    return await chat_service.chat(request, user_id=current_user.id)
