from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Dict

from app.core.database import get_db
from app.models.user import User, UserRoleEnum
from app.schemas.user import UserResponse
from app.dependencies import get_current_user
from app.utils.email import send_welcome_email

# --- Router Definitions ---
router = APIRouter(
    prefix="/api/v1/users", 
    tags=["User Management👥"]
)

dashboard_router = APIRouter(
    prefix="/api/v1/dashboard", 
    tags=["User Dashboard"]
)

# --- User Management Endpoints ---

@router.get("/me", response_model=UserResponse)
async def get_my_profile(current_user: User = Depends(get_current_user)):
    """
    Retrieve the profile information of the currently authenticated user.
    """
    return current_user

# --- Dashboard Endpoints ---

@dashboard_router.get("/stats", response_model=Dict[str, str])
async def get_user_stats(current_user: User = Depends(get_current_user)):
    """
    Fetch high-level dashboard statistics for the logged-in user.
    """
    return {
        "full_name": current_user.full_name,
        "borrow_limit": str(current_user.borrow_limit),
        "status": "Active" if current_user.is_active else "Inactive"
    }