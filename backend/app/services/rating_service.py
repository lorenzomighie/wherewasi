# from sqlalchemy.ext.asyncio import AsyncSession
# from sqlalchemy.future import select
# from app.models.models import UserRating # Il modello SQLAlchemy (Tabella)
# from app.schemas.schemas import RatingCreate # Lo schema Pydantic

# class RatingService:
#     @staticmethod
#     async def create_or_update_rating(db: AsyncSession, rating_data: RatingCreate) -> UserRating:
#         # 1. LOGICA DI BUSINESS: Controlliamo se l'utente ha già recensito questo contenuto
#         query = select(UserRating).where(
#             UserRating.user_id == rating_data.user_id,
#             UserRating.media_id == rating_data.media_id
#         )
#         result = await db.execute(query)
#         existing_rating = result.scalar_one_or_none()

#         if existing_rating:
#             # Se esiste già, aggiorniamo il voto e il commento
#             existing_rating.score = rating_data.score
#             existing_rating.comment = rating_data.comment
#             await db.commit()
#             await db.refresh(existing_rating)
#             return existing_rating
        
#         # 2. Se non esiste, creiamo un nuovo record
#         new_rating = UserRating(
#             user_id=rating_data.user_id,
#             media_id=rating_data.media_id,
#             rating=rating_data.score,
#             # comment=rating_data.comment
#         )
#         db.add(new_rating)
#         await db.commit()
#         await db.refresh(new_rating)
#         return new_rating

#     @staticmethod
#     async def get_ratings_by_user(db: AsyncSession, user_id: int) -> list[UserRating]:
#         # Semplice query per recuperare i voti di un utente
#         query = select(UserRating).where(UserRating.user_id == user_id)
#         result = await db.execute(query)
#         return list(result.scalars().all())
