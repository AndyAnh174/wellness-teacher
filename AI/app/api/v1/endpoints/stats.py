from typing import Annotated
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.schemas.stats import StatsResponse
from app.models.user import User
from app.models.document import Document
from app.api import deps

router = APIRouter()

@router.get("/", response_model=StatsResponse)
async def get_stats(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: User = Depends(deps.get_current_admin_user)
):
    """
    Get System Stats (Users, Documents). Only for Admin.
    """
    total_users_query = select(func.count()).select_from(User)
    active_users_query = select(func.count()).select_from(User).where(User.is_active == True)
    total_docs_query = select(func.count()).select_from(Document)
    
    total_users = await db.scalar(total_users_query)
    active_users = await db.scalar(active_users_query)
    total_docs = await db.scalar(total_docs_query)
    
    return StatsResponse(
        total_users=total_users or 0,
        active_users=active_users or 0,
        total_documents=total_docs or 0
    )
