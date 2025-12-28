from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.services.user_service import user_service
from app.schemas.user import UserCreate, UserInDB
from app.models.user import User
from app.api import deps

router = APIRouter()

@router.post("/", response_model=UserInDB)
async def create_user(
    user_in: UserCreate,
    db: Annotated[AsyncSession, Depends(get_db)]
):
    """
    Create new user.
    """
    user = await user_service.get_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system",
        )
    user = await user_service.create(db, user_in=user_in)
    return user

@router.get("/me", response_model=UserInDB)
async def read_user_me(
    current_user: Annotated[User, Depends(deps.get_current_active_user)]
):
    """
    Get current user.
    """
    return current_user

@router.get("/", response_model=list[UserInDB])
async def read_users(
    db: Annotated[AsyncSession, Depends(get_db)],
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_admin_user),
):
    """
    Retrieve users. Only for Admin.
    """
    result = await db.execute(select(User).offset(skip).limit(limit))
    return result.scalars().all()
