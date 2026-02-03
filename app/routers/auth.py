# app/routers/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.crud import user as crud_user
from app.models.user import User, UserRoleEnum
from app.schemas.user import RegisterRequest, LoginRequest, AuthResponse
from app.utils.security import create_access_token

router = APIRouter(tags=["Authentication"])

@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED, summary="Register a new user", description="Create a new student/member account.")
async def register_user(request: RegisterRequest, db: AsyncSession = Depends(get_db)):
    existing_user = await crud_user.get_user_by_username(db, request.username)
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    user = await crud_user.create_user(db, request, role=UserRoleEnum.USER)
    token = create_access_token({"sub": str(user.id), "role": user.role.value})  
    return AuthResponse(token=token, id=user.id, email=user.email, username=user.username, role=user.role.value)


@router.post("/register-admin", response_model=AuthResponse, status_code=status.HTTP_201_CREATED, summary="Register a new admin", description="Create a new administrator account (for initial setup or internal use).")
async def register_admin(request: RegisterRequest, db: AsyncSession = Depends(get_db)):
    existing_user = await crud_user.get_user_by_username(db, request.username)
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    user = await crud_user.create_user(db, request, role=UserRoleEnum.ADMIN)
    token = create_access_token({"sub": str(user.id), "role": user.role.value})  
    return AuthResponse(token=token, id=user.id, email=user.email, username=user.username, role=user.role.value)


@router.post("/login", response_model=AuthResponse, summary="User login", description="Authenticate a user and return a JWT access token.")
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    user = await crud_user.authenticate_user(db, request.username, request.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    
    token = create_access_token({"sub": str(user.id), "role": user.role.value}) 
    return AuthResponse(token=token, id=user.id, email=user.email, username=user.username, role=user.role.value)
