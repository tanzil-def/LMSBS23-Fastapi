from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.settings import AdminSettings
from typing import Optional

async def get_settings(db: AsyncSession) -> AdminSettings:
    """Get the single admin settings row (create if not exists)"""
    stmt = select(AdminSettings)
    result = await db.execute(stmt)
    settings = result.scalars().first()
    
    if not settings:
        settings = AdminSettings()
        db.add(settings)
        await db.commit()
        await db.refresh(settings)
    return settings

async def set_borrow_day_limit(db: AsyncSession, value: int) -> AdminSettings:
    settings = await get_settings(db)
    settings.borrow_day_limit = value
    await db.commit()
    await db.refresh(settings)
    return settings

async def set_borrow_extend_limit(db: AsyncSession, value: int) -> AdminSettings:
    settings = await get_settings(db)
    settings.borrow_extend_limit = value
    await db.commit()
    await db.refresh(settings)
    return settings

async def set_borrow_book_limit(db: AsyncSession, value: int) -> AdminSettings:
    settings = await get_settings(db)
    settings.borrow_book_limit = value
    await db.commit()
    await db.refresh(settings)
    return settings

async def set_booking_days_limit(db: AsyncSession, value: int) -> AdminSettings:
    settings = await get_settings(db)
    settings.booking_days_limit = value
    await db.commit()
    await db.refresh(settings)
    return settings
