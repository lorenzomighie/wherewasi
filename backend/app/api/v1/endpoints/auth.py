from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_db
from app.schemas.schemas import LoginRequest, LoginResponse
from typing import List
from app.services.user_service import AuthService

router = APIRouter()

@router.post("/login", response_model=LoginResponse)
async def login(
    login_request: LoginRequest,
    db: AsyncSession = Depends(get_db)
):
    try:
        return await AuthService.authenticate(db, login_request)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )


# login utente e rilascio token
# @router.post("/logout", response_model=UserResponse)
# async def get_current_user():
#     """Get current authenticated user"""
#     # TODO: Implement authentication and get current user
#     pass


# TODO: integrazione OIDC