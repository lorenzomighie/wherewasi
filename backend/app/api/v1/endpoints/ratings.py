from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_db
from app.schemas.schemas import RatingCreate, RatingResponse
from app.services.rating_service import RatingService

router = APIRouter()

@router.post("/", response_model=RatingResponse) # NB FastApi automaticamente converte il modello SQLAlchemy in schema Pydantic ovvero l'oggetto db UserRating e lo trasforma in RatingResponse (per il frontend)
async def create_rating(
    rating: RatingCreate,
    # current_user: User = Depends(get_current_user), # va preso dalla sessione dell'utente corrente
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Create or update user rating"""
    # L'endpoint delega tutta l'intelligenza al servizio
    try:
        new_rating = await RatingService.create_or_update_rating(db, rating, user_id)
        # FastAPI vede 'response_model=RatingResponse' e converte l'oggetto DB in JSON
        return new_rating
    except Exception as e:
        # Se succede qualcosa a livello logico/DB, l'endpoint si occupa di tradurlo in HTTP
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f"Impossibile salvare la recensione: {str(e)}"
        )

@router.get("/user/{user_id}", response_model=list[RatingResponse])
async def get_user_ratings(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get all ratings by user"""
    ratings = await RatingService.get_ratings_by_user(db, user_id)
    
    # Un po' di logica legata solo al web: se non trovo nulla, posso decidere di dare un 404
    if not ratings:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Nessuna recensione trovata per questo utente"
        )
        
    return ratings


@router.get("/user/{rating_id}", response_model=RatingResponse)
async def get_rating_by_id(
    rating_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific rating by ID"""
    rating = await RatingService.get_rating_by_id(db, rating_id)
    
    # Un po' di logica legata solo al web: se non trovo nulla, posso decidere di dare un 404
    if rating is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Nessuna recensione trovata con questo ID"
        )
        
    return rating