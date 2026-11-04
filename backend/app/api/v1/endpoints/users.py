from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_db
from app.schemas.schemas import UserCreate, UserResponse
from typing import List
from app.services.user_service import UserService

router = APIRouter()


# registrazione utente
@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new user"""
    return await UserService.create_user(db, user)


# @router.get("/me", response_model=UserResponse)
# async def get_current_user_info(
#     current_user: User = Depends(get_current_user) # TODO capire perché modello pydantic
#     ):
#     """Get current authenticated user"""
#     return current_user


@router.get("/{user_id}", response_model=UserResponse)
async def get_user_by_id(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get user by ID"""
    user = await UserService.get_user_by_id(db, user_id)

    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    return user

@router.get("/", response_model=List[UserResponse])
async def get_users(
    db: AsyncSession = Depends(get_db)
):
    """Get all users"""
    return await UserService.get_users(db)
