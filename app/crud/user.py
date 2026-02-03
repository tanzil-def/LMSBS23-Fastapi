from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User, UserRoleEnum
from app.schemas.user import RegisterRequest
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def get_user(db: AsyncSession, user_id: int):
    """Get a user by ID (used in get_current_user dependency)"""
    result = await db.execute(select(User).where(User.id == user_id))
    return result.scalars().first()

async def get_user_by_username(db: AsyncSession, username: str):
    """Get a user by username (used in authentication)"""
    result = await db.execute(select(User).where(User.username == username))
    return result.scalars().first()

async def create_user(db: AsyncSession, user_in: RegisterRequest, role: UserRoleEnum = UserRoleEnum.USER):
    """Create a new user with hashed password"""
    hashed_password = pwd_context.hash(user_in.password)
    db_user = User(
        username=user_in.username,
        name=user_in.name,
        email=user_in.email,
        password=hashed_password,
        role=role
    )
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

async def authenticate_user(db: AsyncSession, username: str, password: str):
    """Authenticate user by verifying username and password"""
    user = await get_user_by_username(db, username)
    if not user or not pwd_context.verify(password, user.password):
        return None
    return user
