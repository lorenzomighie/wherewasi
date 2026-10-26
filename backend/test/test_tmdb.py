
import asyncio

from app.services.providers.tmdb_service import TMDBService


async def main():
    media = await TMDBService.get_media(
        external_id="550",
        media_type="movie",
    )

    print(media)


if __name__ == "__main__":
    asyncio.run(main())
