from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.core.database import get_db
from app.crud import notification as crud_notification
from app.schemas.notification import NotificationCreate, NotificationResponse, EmailNotificationRequest

router = APIRouter(tags=["Notifications"])

@router.post("/", response_model=NotificationResponse)
async def create_notification(notification: NotificationCreate, db: AsyncSession = Depends(get_db)):
    return await crud_notification.create_notification(db, notification)

@router.get("/unread/{recipient_id}", response_model=List[NotificationResponse])
async def get_unread(recipient_id: int, db: AsyncSession = Depends(get_db)):
    return await crud_notification.get_unread_notifications(db, recipient_id)

@router.put("/mark-read/{notification_id}", response_model=NotificationResponse)
async def mark_read(notification_id: int, db: AsyncSession = Depends(get_db)):
    return await crud_notification.mark_as_read(db, notification_id)

@router.post("/send-email")
async def send_email_notification(request: EmailNotificationRequest):
    # This remains a placeholder or uses an external service
    return {"message": f"Email sent to {request.email}"}
