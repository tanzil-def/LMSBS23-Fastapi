from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base
import enum

class DonationStatus(str, enum.Enum):
    pending = "pending"
    accepted = "accepted"
    rejected = "rejected"

class DonationRequest(Base):
    __tablename__ = "donation_requests"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    book_title = Column(String(255), nullable=False)
    category = Column(String(100), nullable=True)         
    quantity_available = Column(Integer, nullable=True)  
    author = Column(String(255), nullable=False)
    bs_email = Column(String(255), nullable=True)       
    bs_id_no = Column(String(50), nullable=False)      
    book_id_no = Column(String(50), nullable=True)   
    description = Column(Text, nullable=True)   
    status = Column(Enum(DonationStatus, native_enum=False), default=DonationStatus.pending, nullable=False)
    admin_notes = Column(Text, nullable=True)

    cover_path = Column(String(255), nullable=True)
    pdf_path = Column(String(255), nullable=True)
    audio_path = Column(String(255), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    user = relationship("User", back_populates="donations")
