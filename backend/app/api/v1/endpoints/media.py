from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_db
from app.schemas.schemas import MediaCreate, MediaResponse

router = APIRouter()

@router.get("/", response_model=list[MediaResponse])
async def get_media_list(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """Get media list"""
    # TODO: Implement get media list
    pass

@router.post("/", response_model=MediaResponse)
async def create_media(
    media: MediaCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create new media entry"""
    # TODO: Implement create media from TMDB data
    pass