from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import List, Dict
from app.core.database import get_db
from app.models.user import User
from app.models.borrow import Borrow, BorrowStatus
from app.schemas.user import UserResponse
from app.dependencies import get_current_user

# -----------------------------
# User Management router
# -----------------------------
router = APIRouter(
    prefix="/api/users",
    tags=["User Management👥"]
)

# -----------------------------
# STATIC routes first (fixed)
# -----------------------------
@router.get("/with-overdue", response_model=List[UserResponse], summary="Get users with overdue books")
async def get_users_with_overdue(db: AsyncSession = Depends(get_db)):
    subquery = select(Borrow.user_id).where(
        Borrow.return_date < func.now(),
        Borrow.status != BorrowStatus.RETURNED
    ).distinct()
    result = await db.execute(select(User).where(User.id.in_(subquery)))
    return result.scalars().all()


@router.get("/search", response_model=List[UserResponse], summary="Search users")
async def search_users(q: str = Query(..., min_length=1), db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.name.ilike(f"%{q}%")))
    return result.scalars().all()


@router.get("/active-borrowers", response_model=List[UserResponse], summary="Get active borrowers")
async def get_active_borrowers(db: AsyncSession = Depends(get_db)):
    subquery = select(Borrow.user_id).where(Borrow.status == BorrowStatus.ACTIVE).distinct()
    result = await db.execute(select(User).where(User.id.in_(subquery)))
    return result.scalars().all()


# -----------------------------
# Remaining routes
# -----------------------------
@router.get("/", response_model=List[UserResponse], summary="Get all users")
async def get_all_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User))
    return result.scalars().all()


@router.get("/{id}", response_model=UserResponse, summary="Get user by ID")
async def get_user_by_id(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.id == id))
    user = result.scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.get("/{id}/statistics", response_model=Dict[str, int], summary="Get user statistics")
async def get_user_statistics(id: int, db: AsyncSession = Depends(get_db)):
    total_borrowed_res = await db.execute(select(func.count()).select_from(Borrow).where(Borrow.user_id == id))
    total_borrowed = total_borrowed_res.scalar()

    total_returned_res = await db.execute(select(func.count()).select_from(Borrow).where(
        Borrow.user_id == id,
        Borrow.status == BorrowStatus.RETURNED
    ))
    total_returned = total_returned_res.scalar()

    total_overdue_res = await db.execute(select(func.count()).select_from(Borrow).where(
        Borrow.user_id == id,
        Borrow.return_date < func.now(),
        Borrow.status != BorrowStatus.RETURNED
    ))
    total_overdue = total_overdue_res.scalar()

    return {
        "total_borrowed_books": total_borrowed or 0,
        "total_returned_books": total_returned or 0,
        "total_overdue_books": total_overdue or 0
    }


# -----------------------------
# Dashboard router (separate prefix)
# -----------------------------
dashboard_router = APIRouter(
    prefix="/api/dashboard", 
    tags=["User Dashboard"]
)

@dashboard_router.get("/me", response_model=UserResponse, summary="Get current user info")
async def get_current_user_info(current_user=Depends(get_current_user)):
    return current_user

@dashboard_router.get("/statistics", response_model=Dict[str, int], summary="Get current user statistics")
async def statistics(db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):
    user_id = current_user.id
    
    total_borrowed_res = await db.execute(select(func.count()).select_from(Borrow).where(Borrow.user_id == user_id))
    total_borrowed_books = total_borrowed_res.scalar()

    total_returned_res = await db.execute(select(func.count()).select_from(Borrow).where(
        Borrow.user_id == user_id,
        Borrow.status == BorrowStatus.RETURNED
    ))
    total_returned_books = total_returned_res.scalar()

    total_overdue_res = await db.execute(select(func.count()).select_from(Borrow).where(
        Borrow.user_id == user_id,
        Borrow.return_date < func.now(),
        Borrow.status != BorrowStatus.RETURNED
    ))
    total_overdue_books = total_overdue_res.scalar()

    return {
        "total_borrowed_books": total_borrowed_books or 0,
        "total_returned_books": total_returned_books or 0,
        "total_overdue_books": total_overdue_books or 0
    }

@dashboard_router.get("/borrowed-books", summary="Get borrowed books with pagination")
async def borrowed_books(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    user_id = current_user.id
    stmt = select(Borrow).where(Borrow.user_id == user_id, Borrow.status == BorrowStatus.ACTIVE)
    
    # Count total
    count_stmt = select(func.count()).select_from(Borrow).where(Borrow.user_id == user_id, Borrow.status == BorrowStatus.ACTIVE)
    total_res = await db.execute(count_stmt)
    total = total_res.scalar() or 0

    # Paginate
    results_res = await db.execute(stmt.offset((page - 1) * page_size).limit(page_size))
    results = results_res.scalars().all()

    return {
        "data": results,
        "meta": {
            "page": page,
            "page_size": page_size,
            "total": total,
            "total_pages": (total + page_size - 1) // page_size if page_size > 0 else 1
        }
    }
