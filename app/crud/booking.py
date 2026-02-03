from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from app.models.booking import Booking
from app.schemas.booking import BookingCreate, BookingUpdate
from typing import List, Optional

async def create_booking(db: AsyncSession, booking_in: BookingCreate, user_id: int):
    # Pydantic V2
    db_booking = Booking(**booking_in.model_dump(exclude={"user_id"}), user_id=user_id)
    db.add(db_booking)
    await db.commit()
    await db.refresh(db_booking)
    # Reload with relations if needed, but return might be basic
    return db_booking

async def get_booking(db: AsyncSession, booking_id: int) -> Optional[Booking]:
    stmt = select(Booking).options(joinedload(Booking.user), joinedload(Booking.book)).where(Booking.id == booking_id)
    result = await db.execute(stmt)
    return result.scalars().first()

async def get_bookings_by_user(db: AsyncSession, user_id: int) -> List[Booking]:
    stmt = select(Booking).options(joinedload(Booking.book), joinedload(Booking.user)).where(Booking.user_id == user_id)
    result = await db.execute(stmt)
    return result.scalars().all()

async def update_booking(db: AsyncSession, booking_id: int, booking_in: BookingUpdate):
    booking = await get_booking(db, booking_id)
    if not booking:
        return None
    for field, value in booking_in.model_dump(exclude_unset=True).items():
        setattr(booking, field, value)
    await db.commit()
    await db.refresh(booking)
    return booking

async def delete_booking(db: AsyncSession, booking_id: int):
    booking = await get_booking(db, booking_id)
    if not booking:
        return None
    await db.delete(booking)
    await db.commit()
    return booking
