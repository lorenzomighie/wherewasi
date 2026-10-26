import asyncio

from app.services.providers.tmdb_service import TMDBService


async def main():
    results = await TMDBService.search(
        query="Fight Club",
        media_type="movie",
    )

    for media in results["results"]:
        print(media)


if __name__ == "__main__":
    asyncio.run(main())