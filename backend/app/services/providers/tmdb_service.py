import httpx

from app.core.config import settings


class TMDBService:
    BASE_URL = "https://api.themoviedb.org/3"

    @staticmethod
    async def get_media(
        external_id: str,
        media_type: str,
    ) -> dict:
        # TMDB supporta questi due tipi di contenuto
        if media_type not in ("movie", "tv"):
            raise ValueError(
                f"Unsupported TMDB media type: {media_type}"
            )

        url = f"{TMDBService.BASE_URL}/{media_type}/{external_id}"

        headers = {
            "Authorization": f"Bearer {settings.TMDB_API_KEY}",
            "accept": "application/json",
        }

        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            data = response.json()

        # I film usano title/original_title,
        # mentre le serie TV usano name/original_name.
        if media_type == "movie":
            title = data.get("title")
            original_title = data.get("original_title")
        else:
            title = data.get("name")
            original_title = data.get("original_name")

        if not title:
            raise ValueError("TMDB response does not contain a title")

        return {
            "title": title,
            "original_title": original_title,
            "overview": data.get("overview"),
            "poster_path": data.get("poster_path"),
        }


    @staticmethod
    async def search(
        query: str,
        media_type: str,
        page: int = 1,
    ) -> dict:
        if media_type not in ("movie", "tv"):
            raise ValueError(
                f"Unsupported TMDB media type: {media_type}"
            )

        url = f"{TMDBService.BASE_URL}/search/{media_type}"

        headers = {
            "Authorization": f"Bearer {settings.TMDB_API_KEY}",
            "accept": "application/json",
        }

        params = {
            "query": query,
            "page": page,
            "language": "it-IT",
            "include_adult": False,
        }

        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(
                url,
                headers=headers,
                params=params,
            )
            response.raise_for_status()
            data = response.json()

        results = []

        for item in data.get("results", []):
            if media_type == "movie":
                title = item.get("title")
                original_title = item.get("original_title")
            else:
                title = item.get("name")
                original_title = item.get("original_name")

            results.append({
                "external_id": str(item["id"]),
                "media_type": media_type,
                "title": title,
                "original_title": original_title,
                "overview": item.get("overview"),
                "poster_path": item.get("poster_path"),
            })

        return {
            "page": data.get("page", page),
            "total_pages": data.get("total_pages", 0),
            "total_results": data.get("total_results", 0),
            "results": results,
        }