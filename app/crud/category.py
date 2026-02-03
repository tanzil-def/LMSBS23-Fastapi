from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.models.category import Category
from app.schemas import category as category_schema

async def create_category(db: AsyncSession, request: category_schema.CategoryCreate):
    result = await db.execute(select(Category).where(Category.name.ilike(request.name)))
    existing = result.scalars().first()
    if existing:
        return None

    category = Category(name=request.name, description=request.description)
    db.add(category)
    await db.commit()
    await db.refresh(category)

    # Re-fetch with books to ensure relationship is loaded (though new category has 0 books)
    # Or just set to 0.
    category.book_count = 0 
    return category

async def get_category_by_id(db: AsyncSession, category_id: int):
    # Eager load books to count them
    stmt = select(Category).options(selectinload(Category.books)).where(Category.id == category_id)
    result = await db.execute(stmt)
    category = result.scalars().first()
    if category:
        category.book_count = len(category.books)
    return category

async def get_all_categories(db: AsyncSession, skip: int = 0, limit: int = 10):
    stmt = select(Category).options(selectinload(Category.books)).offset(skip).limit(limit)
    result = await db.execute(stmt)
    categories = result.scalars().all()
    for c in categories:
        c.book_count = len(c.books)
    return categories

async def get_all_categories_list(db: AsyncSession):
    stmt = select(Category).options(selectinload(Category.books))
    result = await db.execute(stmt)
    categories = result.scalars().all()
    for c in categories:
        c.book_count = len(c.books)
    return categories

async def update_category(db: AsyncSession, category_id: int, request: category_schema.CategoryUpdate):
    stmt = select(Category).options(selectinload(Category.books)).where(Category.id == category_id)
    result = await db.execute(stmt)
    category = result.scalars().first()
    if not category:
        return None

    dup_result = await db.execute(select(Category).where(Category.name.ilike(request.name), Category.id != category_id))
    duplicate = dup_result.scalars().first()
    if duplicate:
        return None

    category.name = request.name
    category.description = request.description
    await db.commit()
    await db.refresh(category)

    category.book_count = len(category.books)
    return category

async def delete_category(db: AsyncSession, category_id: int):
    stmt = select(Category).options(selectinload(Category.books)).where(Category.id == category_id)
    result = await db.execute(stmt)
    category = result.scalars().first()
    if not category:
        return False

    if category.books and len(category.books) > 0:
        return False

    await db.delete(category)
    await db.commit()
    return True
