from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.base import get_db
from app.models.models import UserAnnotation, Media
from app.schemas.schemas import AnnotationCreate, AnnotationResponse

router = APIRouter()

@router.post("/", response_model=AnnotationResponse)
async def create_annotation(
    annotation: AnnotationCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create new annotation"""
    
    # TODO: Get current user from authentication
    # current_user = Depends(get_current_user)
    # user_id = current_user.id
    user_id = 1  # Placeholder - replace with actual authenticated user
    
    # Verify that the media exists
    media_query = select(Media).where(Media.id == annotation.media_id)
    result = await db.execute(media_query)
    media = result.scalar_one_or_none()
    
    if not media:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Media with id {annotation.media_id} not found"
        )
    
    # Create new annotation
    db_annotation = UserAnnotation(
        user_id=user_id,
        media_id=annotation.media_id,
        title=annotation.title,
        content=annotation.content,
        is_public=annotation.is_public
    )
    
    db.add(db_annotation)
    await db.commit()
    await db.refresh(db_annotation)
    
    return db_annotation

@router.get("/media/{media_id}", response_model=list[AnnotationResponse])
async def get_media_annotations(
    media_id: int,
    public_only: bool = False,
    db: AsyncSession = Depends(get_db)
):
    """Get annotations for a media item"""
    
    # Base query for annotations of the specified media
    query = select(UserAnnotation).where(UserAnnotation.media_id == media_id)
    
    # If public_only is True, filter only public annotations
    if public_only:
        query = query.where(UserAnnotation.is_public == True)
    
    # Execute query
    result = await db.execute(query)
    annotations = result.scalars().all()
    
    return annotations