from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from sqlalchemy.sql import func
from app.db.base import Base
import enum

# Enum for SQLAlchemy
class NotificationTypeEnum(str, enum.Enum):
    INFO = "INFO"
    ALERT = "ALERT"
    WARNING = "WARNING"
    EMAIL = "EMAIL"

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    recipient_id = Column(Integer, nullable=False) 
    title = Column(String(255), nullable=False)
    message = Column(String(1000), nullable=False)
    type = Column(Enum(NotificationTypeEnum), nullable=False, default=NotificationTypeEnum.INFO)
    is_read = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
