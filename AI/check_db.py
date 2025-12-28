import asyncio
import asyncpg
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text

DATABASE_URL = "postgresql+asyncpg://admin:your_strong_password@127.0.0.1:5432/chatbot_db"

async def check_asyncpg():
    print(f"Testing asyncpg connection to {DATABASE_URL}...")
    try:
        conn = await asyncpg.connect(user="admin", password="your_strong_password",
                                     database="chatbot_db", host="127.0.0.1", port=5432)
        print("✅ asyncpg connection successful!")
        await conn.close()
    except Exception as e:
        print(f"❌ asyncpg connection failed: {e}")

async def check_sqlalchemy():
    print(f"Testing SQLAlchemy connection...")
    try:
        engine = create_async_engine(DATABASE_URL)
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
        print("✅ SQLAlchemy connection successful!")
    except Exception as e:
        print(f"❌ SQLAlchemy connection failed: {e}")

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(check_asyncpg())
    loop.run_until_complete(check_sqlalchemy())
