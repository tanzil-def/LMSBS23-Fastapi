from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from app.crud import donation as donation_crud
from app.schemas import donation as donation_schema
from app.core.database import get_db
from app.models.user import User
from app.dependencies import get_current_user 
import shutil
import os

router = APIRouter(tags=["Donation Requests"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def save_file(file: UploadFile, subfolder: str) -> Optional[str]:
    if not file:
        return None
    path = os.path.join(UPLOAD_DIR, subfolder, file.filename)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return path


@router.post("/create", response_model=donation_schema.DonationResponse)
async def create_donation_request(
    book_title: str = Form(...),
    category: Optional[str] = Form(None),
    quantity_available: Optional[int] = Form(None),
    author: str = Form(...),
    bs_email: Optional[str] = Form(None),
    bs_id_no: str = Form(...),
    book_id_no: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    cover: Optional[UploadFile] = File(None),
    pdf: Optional[UploadFile] = File(None),
    audio: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    cover_path = save_file(cover, "cover") if cover else None
    pdf_path = save_file(pdf, "pdf") if pdf else None
    audio_path = save_file(audio, "audio") if audio else None

    donation = await donation_crud.create_donation_request(
        db,
        donation_schema.DonationCreate(
            user_id=current_user.id,
            book_title=book_title,
            category=category,
            quantity_available=quantity_available,
            author=author,
            bs_email=bs_email,
            bs_id_no=bs_id_no,
            book_id_no=book_id_no,
            description=description
        ),
        cover_path,
        pdf_path,
        audio_path
    )
    return donation


@router.get("/list", response_model=List[donation_schema.DonationResponse])
async def get_all_donations(
    user_id: Optional[int] = None,
    status: Optional[donation_schema.DonationStatusEnum] = None,
    skip: int = 0,
    limit: int = 10,
    db: AsyncSession = Depends(get_db),
):
    return await donation_crud.get_all_donation_requests(db, user_id, status, skip, limit)

                                                   
@router.get("/retrieve/{id}", response_model=donation_schema.DonationResponse)
async def retrieve_donation(id: int, db: AsyncSession = Depends(get_db)):
    donation = await donation_crud.get_donation_request_by_id(db, id)
    if not donation:
        raise HTTPException(status_code=404, detail="Donation request not found")
    return donation


@router.put("/edit/{id}", response_model=donation_schema.DonationResponse)
async def edit_donation(id: int, request: donation_schema.DonationUpdate, db: AsyncSession = Depends(get_db)):
    donation = await donation_crud.update_donation_request(db, id, request)
    if not donation:
        raise HTTPException(status_code=400, detail="Cannot update donation request")
    return donation


@router.delete("/delete/{id}", status_code=204)
async def delete_donation(id: int, db: AsyncSession = Depends(get_db)):
    success = await donation_crud.delete_donation_request(db, id)
    if not success:
        raise HTTPException(status_code=404, detail="Cannot delete donation request")
    return None


@router.put("/status/{id}", response_model=donation_schema.DonationResponse)
async def update_status(id: int, request: donation_schema.DonationStatusUpdate, db: AsyncSession = Depends(get_db)):
    donation = await donation_crud.update_donation_status(db, id, request.status, request.admin_notes)
    if not donation:
        raise HTTPException(status_code=400, detail="Invalid status or donation not found")
    return donation


@router.get("/pending", response_model=List[donation_schema.DonationResponse])
async def pending_donations(db: AsyncSession = Depends(get_db)):
    return await donation_crud.get_all_donation_requests(db, status=donation_schema.DonationStatusEnum.pending)


@router.get("/accepted", response_model=List[donation_schema.DonationResponse])
async def accepted_donations(db: AsyncSession = Depends(get_db)):
    return await donation_crud.get_all_donation_requests(db, status=donation_schema.DonationStatusEnum.accepted)


@router.get("/rejected", response_model=List[donation_schema.DonationResponse])
async def rejected_donations(db: AsyncSession = Depends(get_db)):
    return await donation_crud.get_all_donation_requests(db, status=donation_schema.DonationStatusEnum.rejected)
