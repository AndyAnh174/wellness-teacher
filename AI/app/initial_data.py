import asyncio
import logging
from app.core.database import AsyncSessionLocal
from app.services.user_service import user_service
from app.schemas.user import UserCreate
from app.models.user import UserRole
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def init_db() -> None:
    async with AsyncSessionLocal() as session:
        user = await user_service.get_by_email(session, email="admin@example.com")
        if not user:
            user_in = UserCreate(
                email="admin@example.com",
                password="admin", # Change this in production!
                full_name="Super Admin",
                role=UserRole.ADMIN,
                is_active=True
            )
            await user_service.create(session, user_in)
            logger.info("✅ Super Admin user created: admin@example.com / admin")
        else:
            logger.info("ℹ️ Super Admin user already exists.")

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(init_db())
