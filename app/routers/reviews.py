from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.crud import review as crud_review
from app.schemas.review import ReviewCreateRequest, ReviewUpdateRequest, ReviewResponse
from app.core.database import get_db

router = APIRouter(tags=["Review Management"])

@router.post("/book/{book_id}", response_model=ReviewResponse)
async def create_review(book_id: int, review: ReviewCreateRequest, db: AsyncSession = Depends(get_db)):
    return await crud_review.create_review(db=db, book_id=book_id, review_in=review)

@router.get("/book/{book_id}", response_model=List[ReviewResponse])
async def get_book_reviews(book_id: int, db: AsyncSession = Depends(get_db)):
    return await crud_review.get_reviews_by_book(db=db, book_id=book_id)

@router.get("/user/{user_id}", response_model=List[ReviewResponse])
async def get_user_reviews(user_id: int, db: AsyncSession = Depends(get_db)):
    return await crud_review.get_reviews_by_user(db=db, user_id=user_id)

@router.put("/{review_id}", response_model=ReviewResponse)
async def update_review(review_id: int, review: ReviewUpdateRequest, db: AsyncSession = Depends(get_db)):
    db_review = await crud_review.update_review(db=db, review_id=review_id, review_in=review)
    if not db_review:
        raise HTTPException(status_code=404, detail="Review not found")
    return db_review

@router.delete("/{review_id}")
async def delete_review(review_id: int, db: AsyncSession = Depends(get_db)):
    db_review = await crud_review.delete_review(db=db, review_id=review_id)
    if not db_review:
        raise HTTPException(status_code=404, detail="Review not found")
    return {"message": "Review deleted successfully"}

@router.get("/stats/{book_id}")
async def get_review_stats(book_id: int, db: AsyncSession = Depends(get_db)):
    return await crud_review.get_review_stats(db=db, book_id=book_id)
