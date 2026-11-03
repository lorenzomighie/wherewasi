from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_db
from app.schemas.schemas import WatchlistCreate, WatchlistResponse
from app.services.watchlist_service import WatchlistService


router = APIRouter()

@router.post("/", response_model=WatchlistResponse)
async def add_to_watchlist(
    watch_item: WatchlistCreate,
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Add item to watchlist"""
    try:
        new_watchitem = await WatchlistService.create_or_update_item(db, watch_item, user_id)
        return new_watchitem
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f"Impossibile salvare l'elemento nella watchlist: {str(e)}"
        )

@router.get("/user/{user_id}", response_model=list[WatchlistResponse])
async def get_user_watchlist(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get all watchlist by user"""
    watchlist = await WatchlistService.get_watchlist_by_user(db, user_id)
    
    # Un po' di logica legata solo al web: se non trovo nulla, posso decidere di dare un 404
    if not watchlist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Nessuna item della watchlist trovato per questo utente"
        )
        
    return watchlist