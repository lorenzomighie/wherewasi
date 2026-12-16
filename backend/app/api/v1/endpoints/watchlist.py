from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_db
from app.schemas.schemas import WatchlistCreate, WatchlistResponse
from app.services.watchlist_service import WatchlistService
from app.core.dependencies import get_current_user
from app.models.models import User

router = APIRouter()

@router.post("/", response_model=WatchlistResponse)
async def add_to_watchlist(
    watch_item: WatchlistCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Add item to watchlist"""
    try:
        new_watchitem = await WatchlistService.create_or_update_item(db, watch_item, current_user.id)
        return new_watchitem
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f"Impossibile salvare l'elemento nella watchlist: {str(e)}"
        )


@router.get("/me")
async def get_my_watchlist(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    return await WatchlistService.get_user_watchlist(
        db,
        current_user.id
    )


@router.get("/all", response_model=list[WatchlistResponse])
async def get_all_items(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    if current_user.id != 3:
        raise HTTPException(
            status_code=403,
            detail="Not authorized"
        )

    return await WatchlistService.get_all_items(db)


@router.get("/user/{user_id}", response_model=list[WatchlistResponse])
async def get_user_watchlist(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get all watchlist by user"""
     # TODO: verificare se current_user
    # può visualizzare la watchlist di user_id
    # protezione temporanea (dopo si puo aggiungere amicizia tra  user)
    if current_user.id != user_id or current_user.id != 3:
        raise HTTPException(
            status_code=403,
            detail="Not authorized"
        )
    watchlist = await WatchlistService.get_user_watchlist(db, user_id)
    
    # Un po' di logica legata solo al web: se non trovo nulla, posso decidere di dare un 404
    if not watchlist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Nessuna item della watchlist trovato per questo utente"
        )
        
    return watchlist
