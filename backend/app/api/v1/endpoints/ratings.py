from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_db
from app.schemas.schemas import RatingCreate, RatingResponse

router = APIRouter()

@router.post("/", response_model=RatingResponse)
async def create_rating(
    rating: RatingCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create or update user rating"""
    # TODO: Implement create/update rating
    pass

@router.get("/user/{user_id}", response_model=list[RatingResponse])
async def get_user_ratings(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get all ratings by user"""
    # TODO: Implement get user ratings
    pass