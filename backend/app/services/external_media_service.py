# external_media_service.py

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
        provider = PROVIDERS.get(source.lower())

        if provider is None:
            raise ValueError(f"Unsupported media source: {source}")

        return await provider.get_media(
            external_id=external_id,
            media_type=media_type,
        )