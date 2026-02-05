import enum
from datetime import datetime
from typing import List, Optional

from sqlalchemy import String, Boolean, DateTime, Enum, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


# --- Enums with String inheritance for JSON compatibility ---

class UserRoleEnum(str, enum.Enum):
    ADMIN = "ADMIN"
    USER = "USER"  # Covers Student/Moodle users as per SRS


class AuthProviderEnum(str, enum.Enum):
    LOCAL = "local"
    MOODLE = "moodle"
    GOOGLE = "google"


class User(Base):
    """
    Highly optimized User model for Library Management System.
    Uses SQLAlchemy 2.0 Mapped syntax for better type safety.
    """
    __tablename__ = "users"

    # Primary ID
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    
    # Core Identity Info
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    hashed_password: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    
    # Auth & Provider Details
    auth_provider: Mapped[AuthProviderEnum] = mapped_column(
        Enum(AuthProviderEnum), 
        nullable=False, 
        default=AuthProviderEnum.LOCAL
    )
    moodle_id: Mapped[Optional[str]] = mapped_column(String(255), unique=True, nullable=True)
    profile_picture: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Business Logic Fields
    role: Mapped[UserRoleEnum] = mapped_column(
        Enum(UserRoleEnum), 
        nullable=False, 
        default=UserRoleEnum.USER
    )
    borrow_limit: Mapped[int] = mapped_column(default=5)
    
    # Status & Flags
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    
    # Audit Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now(), 
        onupdate=func.now()
    )

    # --- Relationships (One-to-Many) ---
    # Using 'List' and type hints for Senior-level clarity
    bookings: Mapped[List["Booking"]] = relationship("Booking", back_populates="user", cascade="all, delete-orphan")
    borrows: Mapped[List["Borrow"]] = relationship("Borrow", back_populates="user", cascade="all, delete-orphan")
    reviews: Mapped[List["Review"]] = relationship("Review", back_populates="user", cascade="all, delete-orphan")
    donations: Mapped[List["DonationRequest"]] = relationship("DonationRequest", back_populates="user", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<User(email={self.email}, role={self.role})>"