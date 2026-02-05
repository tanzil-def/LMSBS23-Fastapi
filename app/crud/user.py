from typing import Optional, Union, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from passlib.context import CryptContext

# Import specific models to avoid confusion
from app.models.user import User, UserRoleEnum, AuthProviderEnum
from app.schemas.user import RegisterRequest

# Production grade password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class CRUDUser:
    """
    Senior-level CRUD operations for User management.
    Handles secure hashing, database integrity, and type safety.
    """

    @staticmethod
    async def get_by_id(db: AsyncSession, user_id: int) -> Optional[User]:
        result = await db.execute(select(User).where(User.id == user_id))
        return result.scalars().first()

    @staticmethod
    async def get_by_email(db: AsyncSession, email: str) -> Optional[User]:
        result = await db.execute(select(User).where(User.email == email))
        return result.scalars().first()

    @staticmethod
    async def create(
        db: AsyncSession, 
        *, 
        user_in: RegisterRequest, 
        role: Optional[UserRoleEnum] = None
    ) -> User:
        """
        Creates a new user record. 
        Default role is set inside the logic to ensure UserRoleEnum is loaded.
        """
        # Senior Tip: Ensure we use the Enum value correctly
        user_role = role or UserRoleEnum.USER
        
        hashed_password = pwd_context.hash(user_in.password)
        
        db_user = User(
            email=user_in.email,
            full_name=user_in.full_name,
            hashed_password=hashed_password,
            phone_number=user_in.phone_number,
            role=user_role,
            auth_provider=AuthProviderEnum.LOCAL,
            borrow_limit=5,
            is_active=True,
            is_verified=False
        )
        
        try:
            db.add(db_user)
            await db.commit()
            await db.refresh(db_user)
            return db_user
        except IntegrityError as e:
            await db.rollback()
            # Log the error here if you have a logger
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists."
            )

    @staticmethod
    async def authenticate(
        db: AsyncSession, 
        *, 
        email: str, 
        password: str
    ) -> Optional[User]:
        """
        Secure authentication logic.
        Validates password only for LOCAL auth providers.
        """
        user = await CRUDUser.get_by_email(db, email)
        
        # Check if user exists and if they have a local password (SSO users don't)
        if not user or not user.hashed_password:
            return None
            
        if not pwd_context.verify(password, user.hashed_password):
            return None
            
        return user

# Initialize the instance
user_crud = CRUDUser()