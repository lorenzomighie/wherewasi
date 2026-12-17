from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_db
from app.schemas.schemas import RatingCreate, RatingResponse
from app.services.rating_service import RatingService
from app.core.dependencies import get_current_user, get_admin_user
from app.models.models import User
from fastapi import Response

router = APIRouter()


@router.post("/", response_model=RatingResponse) # NB FastApi automaticamente converte il modello SQLAlchemy in schema Pydantic ovvero l'oggetto db UserRating e lo trasforma in RatingResponse (per il frontend)
async def create_rating(
    rating: RatingCreate,
    current_user: User = Depends(get_current_user), # va preso dalla sessione dell'utente corrente
    db: AsyncSession = Depends(get_db)
):
    """Create or update user rating"""
    # L'endpoint delega tutta l'intelligenza al servizio
    try:
        new_rating = await RatingService.create_or_update_rating(db, rating, current_user.id)
        # FastAPI vede 'response_model=RatingResponse' e converte l'oggetto DB in JSON
        return new_rating
    except Exception as e:
        # Se succede qualcosa a livello logico/DB, l'endpoint si occupa di tradurlo in HTTP
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f"Impossibile salvare la recensione: {str(e)}"
        )


@router.get("/me")
async def get_my_ratings(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    return await RatingService.get_user_ratings(
        db,
        current_user.id
    )


@router.get("/all", response_model=list[RatingResponse])
async def get_all_ratings(
    current_user: User = Depends(get_admin_user),
    db: AsyncSession = Depends(get_db)
):

    return await RatingService.get_all_ratings(db)


@router.get("/user/{user_id}", response_model=list[RatingResponse])
async def get_user_ratings(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get all ratings by user"""
    # TODO: verificare se current_user
    # può visualizzare la watchlist di user_id
    # protezione temporanea (dopo si puo aggiungere amicizia tra  user)
    if current_user.id != user_id and current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Not authorized"
        )
    ratings = await RatingService.get_user_ratings(db, user_id)
    
    # Un po' di logica legata solo al web: se non trovo nulla, posso decidere di dare un 404
    if not ratings:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Nessuna recensione trovata per questo utente"
        )
        
    return ratings


@router.get("/{rating_id}", response_model=RatingResponse)
async def get_rating_by_id(
    rating_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get a specific rating by ID"""
    rating = await RatingService.get_rating(db, rating_id, current_user.id, current_user.role == "admin")
    
    # Un po' di logica legata solo al web: se non trovo nulla, posso decidere di dare un 404
    if rating is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Nessuna recensione trovata con questo ID"
        )
        
    return rating


@router.delete("/{rating_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_rating(
    rating_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    deleted = await RatingService.delete_rating(
        db,
        rating_id,
        current_user.id,
        current_user.role == "admin"
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rating non trovato"
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)