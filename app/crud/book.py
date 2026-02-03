from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.models.book import Book

MEDIA_URL = "http://127.0.0.1:8000/media"

def format_book_urls(book: Book) -> Book:
    """
    Add full URLs for cover, pdf_file, and audio_file if they are filenames.
    If the field already has a URL (starts with http), leave it as is.
    """
    if book.cover and not book.cover.startswith("http"):
        book.cover = f"{MEDIA_URL}/cover/{book.cover}"
    if book.pdf_file and not book.pdf_file.startswith("http"):
        book.pdf_file = f"{MEDIA_URL}/pdf/{book.pdf_file}"
    if book.audio_file and not book.audio_file.startswith("http"):
        book.audio_file = f"{MEDIA_URL}/audio/{book.audio_file}"
    return book

# ------------------------------
# CRUD Operations
# ------------------------------

async def get_all_books(db: AsyncSession):
    result = await db.execute(select(Book))
    books = result.scalars().all()
    return [format_book_urls(book) for book in books]

async def get_book(db: AsyncSession, book_id: int):
    result = await db.execute(select(Book).where(Book.id == book_id))
    book = result.scalars().first()
    return format_book_urls(book) if book else None

async def is_book_available(db: AsyncSession, book_id: int):
    book = await get_book(db, book_id)
    return book and book.copies_available > 0

async def create_book(db: AsyncSession, book_in: dict):
    """
    Create book with file names or URLs. Both uploaded files and URLs work.
    """
    db_book = Book(**book_in)
    db.add(db_book)
    await db.commit()
    await db.refresh(db_book)
    return format_book_urls(db_book)

async def update_book(db: AsyncSession, book_id: int, book_in: dict):
    result = await db.execute(select(Book).where(Book.id == book_id))
    db_book = result.scalars().first()
    if not db_book:
        return None
    for field, value in book_in.items():
        setattr(db_book, field, value)
    await db.commit()
    await db.refresh(db_book)
    return format_book_urls(db_book)

async def delete_book(db: AsyncSession, book_id: int):
    result = await db.execute(select(Book).where(Book.id == book_id))
    db_book = result.scalars().first()
    if not db_book:
        return None
    try:
        await db.delete(db_book)
        await db.commit()
        return {"message": f"Book with id {book_id} deleted successfully."}
    except Exception as e:
        await db.rollback()
        raise e

async def get_books_by_category(db: AsyncSession, category_id: int):
    result = await db.execute(select(Book).where(Book.category_id == category_id))
    books = result.scalars().all()
    return [format_book_urls(book) for book in books]

async def get_recommended_books(db: AsyncSession, limit: int = 10):
    result = await db.execute(select(Book).order_by(desc(Book.average_rating)).limit(limit))
    books = result.scalars().all()
    return [format_book_urls(book) for book in books]

async def get_popular_books(db: AsyncSession, limit: int = 10):
    result = await db.execute(select(Book).order_by(desc(Book.copies_total)).limit(limit))
    books = result.scalars().all()
    return [format_book_urls(book) for book in books]

async def get_new_collection(db: AsyncSession, limit: int = 10):
    result = await db.execute(select(Book).order_by(desc(Book.created_at)).limit(limit))
    books = result.scalars().all()
    return [format_book_urls(book) for book in books]
