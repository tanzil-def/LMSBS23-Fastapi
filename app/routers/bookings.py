from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.core.database import get_db
from app.schemas.booking import BookingCreate, BookingResponse, BookingUpdate
from app.crud import booking as crud_booking
from app.dependencies import get_current_user, require_admin

router = APIRouter(tags=["Bookings"])

@router.post("/create", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
async def create_booking(request: BookingCreate, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):
    return await crud_booking.create_booking(db, request, user_id=current_user.id)

@router.get("/user/me", response_model=List[BookingResponse])
async def get_my_bookings(db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):
    return await crud_booking.get_bookings_by_user(db, user_id=current_user.id)

@router.put("/update/{id}", response_model=BookingResponse)
async def update_booking(id: int, request: BookingUpdate, db: AsyncSession = Depends(get_db), current_user=Depends(require_admin)):
    booking = await crud_booking.update_booking(db, id, request)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

@router.delete("/delete/{id}", response_model=BookingResponse)
async def delete_booking(id: int, db: AsyncSession = Depends(get_db), current_user=Depends(require_admin)):
    booking = await crud_booking.delete_booking(db, id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking
