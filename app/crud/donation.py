from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from datetime import datetime
from typing import List, Optional
from app.models.donation import DonationRequest, DonationStatus
from app.schemas import donation as donation_schema

# ---------- CREATE DONATION ----------
async def create_donation_request(
    db: AsyncSession, 
    request: donation_schema.DonationCreate,
    cover_path: Optional[str] = None,
    pdf_path: Optional[str] = None,
    audio_path: Optional[str] = None,
):
    donation = DonationRequest(
        user_id=request.user_id,
        book_title=request.book_title,
        category=request.category,
        quantity_available=request.quantity_available,
        author=request.author,
        bs_email=request.bs_email,
        bs_id_no=request.bs_id_no,
        book_id_no=request.book_id_no,
        description=request.description,
        status=DonationStatus.pending,
        cover_path=cover_path,
        pdf_path=pdf_path,
        audio_path=audio_path
    )
    db.add(donation)
    await db.commit()
    await db.refresh(donation)
    return donation

# ---------- GET ALL DONATIONS ----------
async def get_all_donation_requests(
    db: AsyncSession, 
    user_id: Optional[int] = None,
    status: Optional[donation_schema.DonationStatusEnum] = None,
    skip: int = 0, 
    limit: int = 10
) -> List[DonationRequest]:
    stmt = select(DonationRequest).options(joinedload(DonationRequest.user))
    if user_id:
        stmt = stmt.where(DonationRequest.user_id == user_id)
    if status:
        stmt = stmt.where(DonationRequest.status == DonationStatus[status.value])
    
    result = await db.execute(stmt.offset(skip).limit(limit))
    return result.scalars().all()

# ---------- GET DONATION BY ID ----------
async def get_donation_request_by_id(db: AsyncSession, donation_id: int):
    stmt = select(DonationRequest).options(joinedload(DonationRequest.user)).where(DonationRequest.id == donation_id)
    result = await db.execute(stmt)
    return result.scalars().first()

# ---------- UPDATE DONATION ----------
async def update_donation_request(db: AsyncSession, donation_id: int, request: donation_schema.DonationUpdate):
    donation = await get_donation_request_by_id(db, donation_id)
    if not donation or donation.status != DonationStatus.pending:
        return None
    donation.book_title = request.book_title
    donation.category = request.category
    donation.quantity_available = request.quantity_available
    donation.author = request.author
    donation.bs_email = request.bs_email
    donation.bs_id_no = request.bs_id_no
    donation.book_id_no = request.book_id_no
    donation.description = request.description
    donation.cover_path = request.cover_path
    donation.pdf_path = request.pdf_path
    donation.audio_path = request.audio_path
    donation.updated_at = datetime.utcnow()
    await db.commit()
    await db.refresh(donation)
    return donation

# ---------- DELETE DONATION ----------
async def delete_donation_request(db: AsyncSession, donation_id: int):
    donation = await get_donation_request_by_id(db, donation_id)
    if not donation or donation.status != DonationStatus.pending:
        return False
    await db.delete(donation)
    await db.commit()
    return True

# ---------- UPDATE STATUS ----------
async def update_donation_status(
    db: AsyncSession, 
    donation_id: int, 
    status: donation_schema.DonationStatusEnum,
    admin_notes: Optional[str] = None
):
    donation = await get_donation_request_by_id(db, donation_id)
    if not donation:
        return None
    donation.status = DonationStatus[status.value]
    donation.admin_notes = admin_notes
    donation.updated_at = datetime.utcnow()
    await db.commit()
    await db.refresh(donation)
    return donation
