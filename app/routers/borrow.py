from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from app.core.database import get_db
from app.crud import borrow as borrow_crud
from app.schemas import borrow as borrow_schema
from app.dependencies import get_current_user, require_admin as get_admin_user

from app.models.user import User

router = APIRouter(tags=["Borrow Management"])

@router.post("/request", response_model=borrow_schema.BorrowResponse, summary="Request a book", description="Request to borrow a book for a specific number of days (default 14).")
async def request_book(
    request: borrow_schema.BorrowCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    borrow = await borrow_crud.create_borrow(db, request, current_user.id)
    if not borrow:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unable to request book (Already borrowed or error)"
        )
    return borrow

@router.post("/return/{book_id}", response_model=borrow_schema.BorrowResponse, summary="Return a book", description="Process the return of a borrowed book.")
async def return_book(
    book_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    borrow = await borrow_crud.return_book(db, current_user.id, book_id)
    if not borrow:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Active borrow record not found"
        )
    return borrow

@router.post("/extend/{book_id}", response_model=borrow_schema.BorrowResponse, summary="Extend borrow period", description="Extend the due date of a borrowed book by a specified number of days.")
async def extend_book(
    book_id: int,
    extend_days: int = 7,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    borrow = await borrow_crud.extend_due_date(db, current_user.id, book_id, extend_days)
    if not borrow:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Active borrow record not found"
        )
    return borrow

@router.get("/my-borrows", response_model=List[borrow_schema.BorrowResponse], summary="Get my borrows", description="Retrieve all borrow records for the current authenticated user.")
async def my_borrows(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await borrow_crud.get_user_borrows(db, current_user.id)

# Admin Endpoints

@router.get("/all", response_model=List[borrow_schema.BorrowResponse], summary="List all borrows (Admin)", description="Admin only: Retrieve all borrow records in the system.")
async def all_borrows(
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    return await borrow_crud.get_all_borrows(db)

@router.get("/active", response_model=List[borrow_schema.BorrowResponse], summary="List active borrows (Admin)", description="Admin only: Retrieve all active borrow records.")
async def active_borrows(
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    return await borrow_crud.get_active_borrows(db)

@router.get("/overdue", response_model=List[borrow_schema.BorrowResponse], summary="List overdue borrows (Admin)", description="Admin only: Retrieve all overdue borrow records.")
async def overdue_borrows(
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    return await borrow_crud.get_overdue_borrows(db)

@router.post("/accept/{user_id}/{book_id}", response_model=borrow_schema.BorrowResponse, summary="Accept borrow request (Admin)", description="Admin only: Accept a pending borrow request.")
async def accept_request(
    user_id: int,
    book_id: int,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    borrow = await borrow_crud.accept_borrow(db, user_id, book_id)
    if not borrow:
        raise HTTPException(status_code=404, detail="Request not found")
    return borrow

@router.post("/reject/{user_id}/{book_id}", response_model=borrow_schema.BorrowResponse, summary="Reject borrow request (Admin)", description="Admin only: Reject a pending borrow request.")
async def reject_request(
    user_id: int,
    book_id: int,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    borrow = await borrow_crud.reject_borrow(db, user_id, book_id)
    if not borrow:
        raise HTTPException(status_code=404, detail="Request not found")
    return borrow

@router.get("/stats", summary="Get borrow statistics (Admin)", description="Admin only: Retrieve global borrowing statistics.")
async def borrow_stats(
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    return await borrow_crud.get_borrow_stats(db)
