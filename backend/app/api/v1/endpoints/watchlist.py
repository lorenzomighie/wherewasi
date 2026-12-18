from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_db
from app.schemas.schemas import WatchlistCreate, WatchlistResponse
from app.services.watchlist_service import WatchlistService
from app.core.dependencies import get_current_user, get_admin_user
from app.models.models import User
from fastapi import Response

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
    current_user: User = Depends(get_admin_user),
    db: AsyncSession = Depends(get_db)
):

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
    if current_user.id != user_id and current_user.role != "admin":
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


@router.get("/{item_id}", response_model=WatchlistResponse)
async def get_watchlist_item(
    item_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    item = await WatchlistService.get_item(
        db,
        item_id,
        current_user.id,
        current_user.role == "admin"
    )

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Elemento della watchlist non trovato"
        )

    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_watchlist_item(
    item_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    deleted = await WatchlistService.delete_item(
        db,
        item_id,
        current_user.id,
        current_user.role == "admin"
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Elemento della watchlist non trovato"
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)