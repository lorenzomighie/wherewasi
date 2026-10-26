import asyncio

from app.db.base import AsyncSessionLocal
from app.schemas.schemas import MediaCreate
from app.services.media_service import MediaService


async def main():
    async with AsyncSessionLocal() as db:
        media_data = MediaCreate(
            source="tmdb",
            external_id="550",
            media_type="movie",
        )

        media = await MediaService.create_media(
            db,
            media_data,
        )

        print("Media creato:")
        print("ID:", media.id)
        print("Source:", media.source)
        print("External ID:", media.external_id)
        print("Type:", media.media_type)
        print("Title:", media.title)
        print("Original title:", media.original_title)
        print("Overview:", media.overview)
        print("Poster:", media.poster_path)


if __name__ == "__main__":
    asyncio.run(main())