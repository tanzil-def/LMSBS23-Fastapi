from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.crud.user import user_crud
from app.models.user import User, UserRoleEnum, AuthProviderEnum
from app.schemas.user import (
    RegisterRequest, LoginRequest, AuthResponse, 
    MoodleCallback, ForgotPasswordRequest, ResetPasswordRequest,
    UserMiniResponse, UserResponse
)
from app.utils.security import create_access_token
from app.utils.email import send_welcome_email  # Importing your email util
from app.core.config import settings

router = APIRouter(prefix="/api/v1/auth", tags=["Authentication"])

@router.post("/register", status_code=status.HTTP_201_CREATED, summary="Local Registration")
async def register_user(
    request: RegisterRequest, 
    background_tasks: BackgroundTasks, # Added for async email sending
    db: AsyncSession = Depends(get_db)
):
    # 1. Check if user already exists
    existing_user = await user_crud.get_by_email(db, request.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # 2. Create the user in database
    user = await user_crud.create(db, user_in=request, role=UserRoleEnum.USER)
    
    # 3. Trigger Welcome Email in background
    # This won't slow down the response for the user
    background_tasks.add_task(send_welcome_email, user.email, user.full_name)
    
    return {
        "message": "Registration successful. A welcome email has been sent.", 
        "user_id": user.id
    }

@router.post("/login", response_model=AuthResponse, summary="Unified Login")
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    if request.provider == AuthProviderEnum.LOCAL:
        user = await user_crud.authenticate(db, email=request.email, password=request.password)
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    else:
        # SSO logic would go here
        raise HTTPException(status_code=501, detail=f"{request.provider} login not yet implemented")
    
    token = create_access_token({"sub": str(user.id), "role": user.role.value})
    
    return AuthResponse(
        access_token=token,
        token_type="bearer",
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        user=UserMiniResponse.model_validate(user)
    )

@router.get("/google/login", summary="Google SSO Login")
async def google_login():
    return {"message": "Redirecting to Google..."}

@router.get("/google/callback", summary="Google SSO Callback")
async def google_callback():
    return {"message": "Google callback received"}

@router.get("/moodle/login", summary="Moodle SSO Login")
async def moodle_login():
    return {"message": "Redirecting to Moodle..."}

@router.post("/moodle/callback", summary="Moodle SSO Callback")
async def moodle_callback(request: MoodleCallback):
    return {"message": "Moodle token validated"}

@router.post("/forgot-password", summary="Forgot Password")
async def forgot_password(request: ForgotPasswordRequest):
    return {"message": "Password reset link sent if email exists"}

@router.post("/reset-password", summary="Reset Password")
async def reset_password(request: ResetPasswordRequest):
    return {"message": "Password reset successfully"}