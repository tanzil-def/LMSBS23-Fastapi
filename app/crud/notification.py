from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from app.models.notification import Notification, NotificationTypeEnum
from app.schemas.notification import NotificationCreate, NotificationUpdate

# Create Notification

async def create_notification(db: AsyncSession, notification_in: NotificationCreate) -> Notification:
    notification = Notification(
        recipient_id=notification_in.recipient_id,
        title=notification_in.title,
        message=notification_in.message,
        type=notification_in.type,  
        is_read=notification_in.is_read
    )
    db.add(notification)
    await db.commit()
    await db.refresh(notification)
    return notification


# Get Unread Notifications

async def get_unread_notifications(db: AsyncSession, recipient_id: int) -> List[Notification]:
    stmt = select(Notification).where(
        Notification.recipient_id == recipient_id,
        Notification.is_read == False
    )
    result = await db.execute(stmt)
    return result.scalars().all()


# Mark Notification as Read
async def mark_as_read(db: AsyncSession, notification_id: int) -> Notification | None:
    stmt = select(Notification).where(Notification.id == notification_id)
    result = await db.execute(stmt)
    notification = result.scalars().first()
    
    if notification:
        notification.is_read = True
        await db.commit()
        await db.refresh(notification)
    return notification
