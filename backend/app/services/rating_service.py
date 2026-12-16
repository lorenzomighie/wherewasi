from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.models import UserRating # Il modello SQLAlchemy (Tabella)
from app.schemas.schemas import RatingCreate # Lo schema Pydantic

class RatingService:
    @staticmethod
    async def create_or_update_rating(db: AsyncSession, rating_data: RatingCreate, user_id: int) -> UserRating:
        query = select(UserRating).where(
            UserRating.user_id == user_id,
            UserRating.media_id == rating_data.media_id
        )
        result = await db.execute(query)
        existing_rating = result.scalar_one_or_none()

        if existing_rating:
            # Se esiste già, aggiorniamo il voto
            existing_rating.rating = rating_data.rating
            await db.commit()
            await db.refresh(existing_rating)
            return existing_rating
        
        # 2. Se non esiste, creiamo un nuovo record
        new_rating = UserRating(
            user_id=user_id,
            media_id=rating_data.media_id,
            rating=rating_data.rating,
        )
        db.add(new_rating)
        await db.commit()
        await db.refresh(new_rating)
        return new_rating

    @staticmethod
    async def get_user_ratings(db: AsyncSession, user_id: int) -> list[UserRating]:
        # Semplice query per recuperare i voti di un utente
        query = select(UserRating).where(UserRating.user_id == user_id)
        result = await db.execute(query)
        return result.scalars().all()


    @staticmethod
    async def get_rating(
        db: AsyncSession,
        rating_id: int,
        user_id: int
    ):
        result = await db.execute(
            select(UserRating).where(
                UserRating.id == rating_id,
                UserRating.user_id == user_id
            )
        )

        return result.scalar_one_or_none()


    @staticmethod
    async def get_all_ratings(db: AsyncSession):
        result = await db.execute(
            select(UserRating)
        )
        return result.scalars().all()