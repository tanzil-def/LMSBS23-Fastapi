from pydantic import BaseModel, EmailStr, ConfigDict, Field
from typing import Optional, Generic, TypeVar, List
from datetime import datetime
from app.models.user import UserRoleEnum, AuthProviderEnum

# --- Base Schemas (For Internal Reuse) ---

class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: UserRoleEnum
    auth_provider: AuthProviderEnum

# --- Auth Request Schemas ---

class RegisterRequest(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=8)
    phone_number: Optional[str] = None

class LoginRequest(BaseModel):
    email: EmailStr
    password: str
    provider: AuthProviderEnum = AuthProviderEnum.LOCAL

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(..., min_length=8)

class MoodleCallback(BaseModel):
    moodle_token: str
    moodle_user_id: str

# --- Response Schemas (Optimized for JSON) ---

class UserMiniResponse(UserBase):
    """Small user object often used inside AuthResponse or Lists"""
    id: int
    moodle_synced: bool = False # Useful for frontend to show moodle icon
    
    model_config = ConfigDict(from_attributes=True)

class AuthResponse(BaseModel):
    """Standard Unified JWT Response"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int  
    user: UserMiniResponse

class UserResponse(UserBase):
    """Full Profile Response"""
    id: int
    phone_number: Optional[str] = None
    moodle_id: Optional[str] = None
    profile_picture: Optional[str] = None
    borrow_limit: int
    is_active: bool
    is_verified: bool 
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

class MessageResponse(BaseModel):
    """Unified Message Response for Success/Error Actions"""
    status: str = "success"
    message: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)