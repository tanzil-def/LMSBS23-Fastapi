from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import List, Optional
from app.models.review import Review
from app.schemas.review import ReviewCreateRequest, ReviewUpdateRequest

async def get_reviews_by_user(db: AsyncSession, user_id: int) -> List[Review]:
    stmt = select(Review).where(Review.user_id == user_id)
    result = await db.execute(stmt)
    return result.scalars().all()

async def get_reviews_by_book(db: AsyncSession, book_id: int) -> List[Review]:
    stmt = select(Review).where(Review.book_id == book_id)
    result = await db.execute(stmt)
    return result.scalars().all()

async def get_review_by_user_and_book(db: AsyncSession, user_id: int, book_id: int) -> Optional[Review]:
    stmt = select(Review).where(Review.user_id == user_id, Review.book_id == book_id)
    result = await db.execute(stmt)
    return result.scalars().first()

async def get_review(db: AsyncSession, review_id: int) -> Optional[Review]:
    stmt = select(Review).where(Review.id == review_id)
    result = await db.execute(stmt)
    return result.scalars().first()

async def create_review(db: AsyncSession, book_id: int, review_in: ReviewCreateRequest) -> Review:
    review = Review(
        user_id=review_in.userId,
        book_id=book_id,
        rating=review_in.rating,
        comment=review_in.comment
    )
    db.add(review)
    await db.commit()
    await db.refresh(review)
    return review

async def update_review(db: AsyncSession, review_id: int, review_in: ReviewUpdateRequest) -> Optional[Review]:
    review = await get_review(db, review_id)
    if review:
        if review_in.rating is not None:
            review.rating = review_in.rating
        if review_in.comment is not None:
            review.comment = review_in.comment
        await db.commit()
        await db.refresh(review)
    return review

async def delete_review(db: AsyncSession, review_id: int):
    review = await get_review(db, review_id)
    if review:
        await db.delete(review)
        await db.commit()
    return review

async def get_review_stats(db: AsyncSession, book_id: int):
    avg_stmt = select(func.avg(Review.rating)).where(Review.book_id == book_id)
    count_stmt = select(func.count(Review.id)).where(Review.book_id == book_id)
    
    avg_result = await db.execute(avg_stmt)
    count_result = await db.execute(count_stmt)
    
    avg_rating = avg_result.scalar() or 0
    total_reviews = count_result.scalar() or 0
    
    return {"average_rating": float(avg_rating), "total_reviews": total_reviews}
