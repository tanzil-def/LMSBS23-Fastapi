from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import joinedload
from datetime import datetime, timedelta
from app.models import borrow as borrow_model
from app.schemas import borrow as borrow_schema

# Borrow Management CRUD

async def create_borrow(db: AsyncSession, request: borrow_schema.BorrowCreate, user_id: int):
    stmt = select(borrow_model.Borrow).where(
        borrow_model.Borrow.user_id == user_id,
        borrow_model.Borrow.book_id == request.book_id,
        borrow_model.Borrow.return_date.is_(None)
    )
    result = await db.execute(stmt)
    active = result.scalars().first()
    
    if active:
        return None

    borrow = borrow_model.Borrow(
        user_id=user_id,
        book_id=request.book_id,
        borrow_date=datetime.utcnow(),
        due_date=datetime.utcnow() + timedelta(days=request.days or 14),
        status=borrow_model.BorrowStatus.REQUESTED,
        extension_count=0
    )
    db.add(borrow)
    await db.commit()
    await db.refresh(borrow)
    
    stmt = select(borrow_model.Borrow).options(
        joinedload(borrow_model.Borrow.user),
        joinedload(borrow_model.Borrow.book)
    ).where(borrow_model.Borrow.id == borrow.id)
    
    result = await db.execute(stmt)
    return result.scalars().first()

async def return_book(db: AsyncSession, user_id: int, book_id: int):
    stmt = select(borrow_model.Borrow).where(
        borrow_model.Borrow.user_id == user_id,
        borrow_model.Borrow.book_id == book_id,
        borrow_model.Borrow.return_date.is_(None)
    )
    result = await db.execute(stmt)
    borrow = result.scalars().first()
    
    if not borrow: return None
    borrow.return_date = datetime.utcnow()
    borrow.status = borrow_model.BorrowStatus.RETURNED
    await db.commit()
    await db.refresh(borrow)
    return borrow

async def extend_due_date(db: AsyncSession, user_id: int, book_id: int, extend_days: int = 7):
    stmt = select(borrow_model.Borrow).where(
        borrow_model.Borrow.user_id == user_id,
        borrow_model.Borrow.book_id == book_id,
        borrow_model.Borrow.return_date.is_(None)
    )
    result = await db.execute(stmt)
    borrow = result.scalars().first()
    
    if not borrow: return None
    borrow.due_date += timedelta(days=extend_days)
    borrow.extension_count += 1
    await db.commit()
    await db.refresh(borrow)
    return borrow

async def get_user_borrows(db: AsyncSession, user_id: int):
    stmt = select(borrow_model.Borrow).options(
        joinedload(borrow_model.Borrow.user),
        joinedload(borrow_model.Borrow.book)
    ).where(borrow_model.Borrow.user_id == user_id)
    
    result = await db.execute(stmt)
    return result.scalars().all()

async def get_all_borrows(db: AsyncSession):
    stmt = select(borrow_model.Borrow).options(
        joinedload(borrow_model.Borrow.user),
        joinedload(borrow_model.Borrow.book)
    )
    result = await db.execute(stmt)
    return result.scalars().all()

async def get_active_borrows(db: AsyncSession):
    stmt = select(borrow_model.Borrow).options(
        joinedload(borrow_model.Borrow.user),
        joinedload(borrow_model.Borrow.book)
    ).where(
        borrow_model.Borrow.return_date.is_(None),
        borrow_model.Borrow.status == borrow_model.BorrowStatus.ACTIVE
    )
    result = await db.execute(stmt)
    return result.scalars().all()

async def get_borrow_by_id(db: AsyncSession, borrow_id: int):
    stmt = select(borrow_model.Borrow).options(
        joinedload(borrow_model.Borrow.user),
        joinedload(borrow_model.Borrow.book)
    ).where(borrow_model.Borrow.id == borrow_id)
    
    result = await db.execute(stmt)
    return result.scalars().first()

async def get_overdue_borrows(db: AsyncSession):
    today = datetime.utcnow()
    stmt = select(borrow_model.Borrow).options(
        joinedload(borrow_model.Borrow.user),
        joinedload(borrow_model.Borrow.book)
    ).where(
        borrow_model.Borrow.return_date.is_(None),
        borrow_model.Borrow.due_date < today
    )
    result = await db.execute(stmt)
    return result.scalars().all()

# Borrow Status Management (Admin)

async def reject_borrow(db: AsyncSession, user_id: int, book_id: int):
    stmt = select(borrow_model.Borrow).where(
        borrow_model.Borrow.user_id == user_id,
        borrow_model.Borrow.book_id == book_id,
        borrow_model.Borrow.return_date.is_(None)
    )
    result = await db.execute(stmt)
    borrow = result.scalars().first()
    
    if not borrow: return None
    borrow.status = borrow_model.BorrowStatus.REJECTED
    await db.commit()
    await db.refresh(borrow)
    return borrow

async def accept_borrow(db: AsyncSession, user_id: int, book_id: int):
    stmt = select(borrow_model.Borrow).where(
        borrow_model.Borrow.user_id == user_id,
        borrow_model.Borrow.book_id == book_id
    )
    result = await db.execute(stmt)
    borrow = result.scalars().first()
    
    if not borrow:
        return None
    borrow.status = borrow_model.BorrowStatus.ACCEPTED
    await db.commit()
    await db.refresh(borrow)
    return borrow

# Borrow Statistics

async def get_borrow_stats(db: AsyncSession):
    total_result = await db.execute(select(func.count(borrow_model.Borrow.id)))
    total = total_result.scalar()
    
    active_result = await db.execute(select(func.count(borrow_model.Borrow.id)).where(
        borrow_model.Borrow.status == borrow_model.BorrowStatus.ACTIVE
    ))
    active = active_result.scalar()
    
    returned_result = await db.execute(select(func.count(borrow_model.Borrow.id)).where(
        borrow_model.Borrow.status == borrow_model.BorrowStatus.RETURNED
    ))
    returned = returned_result.scalar()
    
    overdue_result = await db.execute(select(func.count(borrow_model.Borrow.id)).where(
        borrow_model.Borrow.return_date.is_(None),
        borrow_model.Borrow.due_date < datetime.utcnow()
    ))
    overdue = overdue_result.scalar()
    
    return {
        "totalBorrows": total,
        "activeBorrows": active,
        "returnedBorrows": returned,
        "overdueBorrows": overdue
    }
