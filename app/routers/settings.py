from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.settings import (
    AdminSettingsResponse,
    BorrowDayLimitRequest,
    BorrowExtendLimitRequest,
    BorrowBookLimitRequest,
    BookingDaysLimitRequest,
)
from app.crud import settings as crud_settings

router = APIRouter(tags=["Admin Settings"])

@router.get("/", response_model=AdminSettingsResponse)
async def get_admin_settings(db: AsyncSession = Depends(get_db)):
    return await crud_settings.get_settings(db)

@router.put("/borrow-day-limit", response_model=AdminSettingsResponse)
async def update_borrow_day_limit(request: BorrowDayLimitRequest, db: AsyncSession = Depends(get_db)):
    return await crud_settings.set_borrow_day_limit(db, request.value)

@router.put("/borrow-extend-limit", response_model=AdminSettingsResponse)
async def update_borrow_extend_limit(request: BorrowExtendLimitRequest, db: AsyncSession = Depends(get_db)):
    return await crud_settings.set_borrow_extend_limit(db, request.value)

@router.put("/borrow-book-limit", response_model=AdminSettingsResponse)
async def update_borrow_book_limit(request: BorrowBookLimitRequest, db: AsyncSession = Depends(get_db)):
    return await crud_settings.set_borrow_book_limit(db, request.value)

@router.put("/booking-days-limit", response_model=AdminSettingsResponse)
async def update_booking_days_limit(request: BookingDaysLimitRequest, db: AsyncSession = Depends(get_db)):
    return await crud_settings.set_booking_days_limit(db, request.value)
