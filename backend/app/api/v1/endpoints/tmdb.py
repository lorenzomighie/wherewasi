# from fastapi import APIRouter, HTTPException, Depends
# from typing import List, Dict, Any
# import httpx
# from app.core.config import settings

# router = APIRouter()

# async def get_tmdb_client():
#     """Get TMDB API client"""
#     return httpx.AsyncClient(
#         base_url=settings.TMDB_BASE_URL,
#         params={"api_key": settings.TMDB_API_KEY},
#         timeout=30.0
#     )

# @router.get("/search/movie")
# async def search_movies(
#     query: str,
#     page: int = 1,
#     client: httpx.AsyncClient = Depends(get_tmdb_client)
# ):
#     """Cerca film su TMDB"""
#     try:
#         response = await client.get(
#             "/search/movie",
#             params={"query": query, "page": page, "language": "it-IT"}
#         )
#         response.raise_for_status()
#         return response.json()
#     except httpx.HTTPError as e:
#         raise HTTPException(status_code=500, detail=f"TMDB API error: {str(e)}")
#     finally:
#         await client.aclose()

# @router.get("/search/tv")
# async def search_tv_shows(
#     query: str,
#     page: int = 1,
#     client: httpx.AsyncClient = Depends(get_tmdb_client)
# ):
#     """Cerca serie TV su TMDB"""
#     try:
#         response = await client.get(
#             "/search/tv",
#             params={"query": query, "page": page, "language": "it-IT"}
#         )
#         response.raise_for_status()
#         return response.json()
#     except httpx.HTTPError as e:
#         raise HTTPException(status_code=500, detail=f"TMDB API error: {str(e)}")
#     finally:
#         await client.aclose()

# @router.get("/movie/{movie_id}")
# async def get_movie_details(
#     movie_id: int,
#     client: httpx.AsyncClient = Depends(get_tmdb_client)
# ):
#     """Ottieni dettagli di un film da TMDB"""
#     try:
#         response = await client.get(
#             f"/movie/{movie_id}",
#             params={"language": "it-IT", "append_to_response": "videos,credits,images"}
#         )
#         response.raise_for_status()
#         return response.json()
#     except httpx.HTTPError as e:
#         raise HTTPException(status_code=404, detail=f"Movie not found: {str(e)}")
#     finally:
#         await client.aclose()

# @router.get("/tv/{tv_id}")
# async def get_tv_details(
#     tv_id: int,
#     client: httpx.AsyncClient = Depends(get_tmdb_client)
# ):
#     """Ottieni dettagli di una serie TV da TMDB"""
#     try:
#         response = await client.get(
#             f"/tv/{tv_id}",
#             params={"language": "it-IT", "append_to_response": "videos,credits,images"}
#         )
#         response.raise_for_status()
#         return response.json()
#     except httpx.HTTPError as e:
#         raise HTTPException(status_code=404, detail=f"TV show not found: {str(e)}")
#     finally:
#         await client.aclose()

# @router.get("/trending/{media_type}/{time_window}")
# async def get_trending(
#     media_type: str,  # "movie", "tv", or "all"
#     time_window: str,  # "day" or "week"
#     page: int = 1,
#     client: httpx.AsyncClient = Depends(get_tmdb_client)
# ):
#     """Ottieni contenuti di tendenza da TMDB"""
#     try:
#         response = await client.get(
#             f"/trending/{media_type}/{time_window}",
#             params={"page": page, "language": "it-IT"}
#         )
#         response.raise_for_status()
#         return response.json()
#     except httpx.HTTPError as e:
#         raise HTTPException(status_code=500, detail=f"TMDB API error: {str(e)}")
#     finally:
#         await client.aclose()