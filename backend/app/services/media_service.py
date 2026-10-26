from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.models import Media # Il modello SQLAlchemy (Tabella)
from typing import List
from app.schemas.schemas import MediaCreate, MediaResponse  # Lo schema Pydantic
from app.services.external_media_service import ExternalMediaService

class MediaService:

    @staticmethod
    async def create_media(db: AsyncSession, media_data: MediaCreate) -> Media:
        # check se media esiste già nel DB
        query = select(Media).where(
            (Media.source == media_data.source) &
            (Media.external_id == media_data.external_id) &
            (Media.media_type == media_data.media_type)
        )
        result = await db.execute(query)
        existing_media = result.scalar_one_or_none()

        if existing_media: # TODO aggiungere un eccezione custom es 409 conflict
            raise ValueError("media already exists")

        external_data = await ExternalMediaService.get_media(
            source=media_data.source,
            external_id=media_data.external_id,
            media_type=media_data.media_type,
        )
        # creare il nuovo media nel DB
        new_media = Media(
            source=media_data.source,
            external_id=media_data.external_id,
            media_type=media_data.media_type,
            title=external_data["title"],
            original_title=external_data["original_title"],
            overview=external_data["overview"],
            poster_path=external_data["poster_path"],
        )
        # il db (AsyncSession) è l'oggetto SqlAlchemy per interagire con il database
        db.add(new_media) # SQLAlchemy vede che created_at non è stato specificato e applica datetime.utcnow()
        await db.commit()  # qui confermiamo le modifiche al database
        await db.refresh(new_media) # qui va al db e aggiorna l'oggetto python con i valori effettivi del db (es. id)
        return new_media

    @staticmethod
    async def get_media_by_id(db: AsyncSession, media_id: int) -> Media:
        query = select(Media).where(
            (Media.id == media_id) 
        )
        result = await db.execute(query)
        media = result.scalar_one_or_none()

        return media

    @staticmethod
    async def get_media_list(db: AsyncSession, skip: int = 0, limit: int = 10) -> List[Media]:
        query = (
            select(Media)
            .offset(skip)
            .limit(limit)
        )
        result = await db.execute(query)
        media_list = result.scalars().all()

        return media_list
