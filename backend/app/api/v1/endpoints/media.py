from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_db
from app.schemas.schemas import MediaCreate, MediaResponse, MediaSearchResponse
from app.services.media_service import MediaService
from app.services.external_media_service import ExternalMediaService
from fastapi import HTTPException, status, Query

router = APIRouter()

@router.post("/", response_model=MediaResponse)
async def create_media(
    media: MediaCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create new media entry"""
    return await MediaService.create_media(db, media)


@router.get("/search", response_model=MediaSearchResponse)
async def search_media(
    q: str = Query(min_length=1),
    source: str = Query(default="tmdb"),
    media_type: str = Query(default="movie"),
    page: int = Query(default=1, ge=1),
):
    try:
        return await ExternalMediaService.search(
            source=source,
            query=q,
            media_type=media_type,
            page=page,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        ) from exc


@router.get("/{media_id}", response_model=MediaResponse)
async def get_media_by_id(
    media_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get user by ID"""
    media = await MediaService.get_media_by_id(db, media_id)

    if media is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Media not found")
    
    return media

@router.get("/", response_model=list[MediaResponse])
async def get_media_list(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """Get media list"""
    return await MediaService.get_media_list(db, skip=skip, limit=limit)
