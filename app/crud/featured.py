from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from typing import List, Optional
from app.models.featured import FeaturedBook
from app.schemas.featured import FeaturedBookCreate, FeaturedBookUpdate

#   CREATE
async def create_featured_book(db: AsyncSession, obj_in: FeaturedBookCreate) -> FeaturedBook:
    db_obj = FeaturedBook(book_id=obj_in.book_id)
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    
    # Eager load book info for response
    stmt = select(FeaturedBook).options(joinedload(FeaturedBook.book)).where(FeaturedBook.id == db_obj.id)
    result = await db.execute(stmt)
    return result.scalars().first()

#   GET SINGLE
async def get_featured_book(db: AsyncSession, featured_id: int) -> Optional[FeaturedBook]:
    stmt = select(FeaturedBook).options(joinedload(FeaturedBook.book)).where(FeaturedBook.id == featured_id)
    result = await db.execute(stmt)
    return result.scalars().first()

#   GET ALL 
async def get_featured_books(db: AsyncSession, skip: int = 0, limit: int = 100) -> List[FeaturedBook]:
    stmt = select(FeaturedBook).options(joinedload(FeaturedBook.book)).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()

#   UPDATE 
async def update_featured_book(db: AsyncSession, db_obj: FeaturedBook, obj_in: FeaturedBookUpdate) -> FeaturedBook:
    if obj_in.book_id is not None:
        db_obj.book_id = obj_in.book_id
    await db.commit()
    await db.refresh(db_obj)
    
    # Refresh with eager load
    stmt = select(FeaturedBook).options(joinedload(FeaturedBook.book)).where(FeaturedBook.id == db_obj.id)
    result = await db.execute(stmt)
    return result.scalars().first()

#  DELETE 
async def delete_featured_book(db: AsyncSession, db_obj: FeaturedBook) -> None:
    await db.delete(db_obj)
    await db.commit()
