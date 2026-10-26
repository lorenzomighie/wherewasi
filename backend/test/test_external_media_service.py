
import asyncio

from app.services.external_media_service import ExternalMediaService


async def main():
    results = await ExternalMediaService.search(
        source="tmdb",
        query="Fight Club",
        media_type="movie",
    )

    print("Totale risultati:", results["total_results"])

    for media in results["results"][:5]:
        print(
            media["external_id"],
            media["title"],
            media["media_type"],
        )


if __name__ == "__main__":
    asyncio.run(main())
