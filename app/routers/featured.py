from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.core.database import get_db
from app.schemas.featured import FeaturedBookCreate, FeaturedBookUpdate, FeaturedBookResponse
from app.crud.featured import (
    create_featured_book,
    get_featured_book,
    get_featured_books,
    update_featured_book,
    delete_featured_book,
)

router = APIRouter(tags=["Featured Books"])

@router.post("/add", response_model=FeaturedBookResponse)
async def add_featured(request: FeaturedBookCreate, db: AsyncSession = Depends(get_db)):
    return await create_featured_book(db, request)

@router.get("/list", response_model=List[FeaturedBookResponse])
async def list_featured(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    return await get_featured_books(db, skip, limit)

@router.get("/retrieve/{id}", response_model=FeaturedBookResponse)
async def retrieve_featured(id: int, db: AsyncSession = Depends(get_db)):
    featured = await get_featured_book(db, id)
    if not featured:
        raise HTTPException(status_code=404, detail="Featured book not found")
    return featured

@router.put("/edit/{id}", response_model=FeaturedBookResponse)
async def edit_featured(id: int, request: FeaturedBookUpdate, db: AsyncSession = Depends(get_db)):
    db_featured = await get_featured_book(db, id)
    if not db_featured:
        raise HTTPException(status_code=404, detail="Featured book not found")
    return await update_featured_book(db, db_featured, request)

@router.delete("/remove/{id}", status_code=204)
async def remove_featured(id: int, db: AsyncSession = Depends(get_db)):
    db_featured = await get_featured_book(db, id)
    if not db_featured:
        raise HTTPException(status_code=404, detail="Featured book not found")
    await delete_featured_book(db, db_featured)
    return None
