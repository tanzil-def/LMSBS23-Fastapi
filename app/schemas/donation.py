from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime
from enum import Enum

class DonationStatusEnum(str, Enum):
    pending = "pending"
    accepted = "accepted"
    rejected = "rejected"

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    full_name: str

    model_config = ConfigDict(from_attributes=True)

class DonationCreate(BaseModel):
    user_id: int
    book_title: str
    category: Optional[str] = None
    quantity_available: Optional[int] = None
    author: str
    bs_email: Optional[str] = None
    bs_id_no: str
    book_id_no: Optional[str] = None
    description: Optional[str] = None
    cover_path: Optional[str] = None
    pdf_path: Optional[str] = None
    audio_path: Optional[str] = None

class DonationUpdate(BaseModel):
    book_title: str
    category: Optional[str] = None
    quantity_available: Optional[int] = None
    author: str
    bs_email: Optional[str] = None
    bs_id_no: str
    book_id_no: Optional[str] = None
    description: Optional[str] = None
    cover_path: Optional[str] = None
    pdf_path: Optional[str] = None
    audio_path: Optional[str] = None

class DonationStatusUpdate(BaseModel):
    status: DonationStatusEnum
    admin_notes: Optional[str] = None

class DonationResponse(BaseModel):
    id: int
    user: UserResponse
    book_title: str
    category: Optional[str] = None
    quantity_available: Optional[int] = None
    author: str
    bs_email: Optional[str] = None
    bs_id_no: str
    book_id_no: Optional[str] = None
    description: Optional[str] = None
    status: DonationStatusEnum
    admin_notes: Optional[str] = None
    cover_path: Optional[str] = None
    pdf_path: Optional[str] = None
    audio_path: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)
