import pytest
import pytest_asyncio
from typing import AsyncGenerator
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.core.database import get_db, Base
from app.core.config import settings
from app.core.security import create_access_token
from app.models.user import User, UserRole

# Use a separate test database or the same one?
# For simplicity, using same DB but we should be careful. 
# Ideally use a test DB.
# But keeping it simple for now as requested.

@pytest.fixture
async def async_client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        yield client
    app.dependency_overrides.clear()

@pytest.fixture
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    # Create a fresh engine for testing to properly bind to the current event loop
    test_engine = create_async_engine(
        settings.DATABASE_URL,
        echo=False,
        future=True,
        pool_pre_ping=True 
    )
    
    TestAsyncSessionLocal = async_sessionmaker(
        bind=test_engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False
    )
    
    async with TestAsyncSessionLocal() as session:
        yield session
    
    await test_engine.dispose()

# Import AsyncSessionLocal from database.py? 
# It wasn't exported in __init__. Let's import from app.core.database

from app.core.database import AsyncSessionLocal

@pytest.fixture
def admin_token() -> str:
    return create_access_token(subject="admin@example.com") # Assumes admin exists from seeding

@pytest.fixture
def headers(admin_token: str):
    return {"Authorization": f"Bearer {admin_token}"}
