
from app.services.providers.tmdb_service import TMDBService


PROVIDERS = {
    "tmdb": TMDBService,
}


class ExternalMediaService:

    @staticmethod
    async def get_media(
        source: str,
        external_id: str,
        media_type: str,
    ) -> dict:
        normalized_source = source.lower()

        provider = PROVIDERS.get(normalized_source)

        if provider is None:
            raise ValueError(
                f"Unsupported media source: {source}"
            )

        return await provider.get_media(
            external_id=external_id,
            media_type=media_type,
        )

    @staticmethod
    async def search(
        source: str,
        query: str,  # ( il titolo )
        media_type: str,
        page: int = 1,
    ) -> dict:
        normalized_source = source.lower()
        provider = PROVIDERS.get(normalized_source)

        if provider is None:
            raise ValueError(
                f"Unsupported media source: {source}"
            )

        results = await provider.search(
            query=query,
            media_type=media_type,
            page=page,
        )

        for item in results["results"]:
            item["source"] = normalized_source

        return results

    
