import asyncio
import sys
from app.core.database import engine
from sqlalchemy import text

async def check_db():
    try:
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
        print("\n✅ Database connection successful!")
    except Exception as e:
        print(f"\n❌ Database connection failed: {e}")
        # Don't fail script if DB not running, just warn
        
def check_imports():
    try:
        from app.main import app
        print("✅ FastAPI app imported successfully!")
    except Exception as e:
        print(f"\n❌ Failed to import main app: {e}")
        sys.exit(1)

if __name__ == "__main__":
    check_imports()
    try:
        asyncio.run(check_db())
    except ImportError:
        # python 3.6 or older issues or just environment
        pass
