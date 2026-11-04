from fastapi import APIRouter
from app.api.v1.endpoints import users , media, ratings, watchlist, auth
api_router = APIRouter()

api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(media.router, prefix="/media", tags=["media"])
api_router.include_router(ratings.router, prefix="/ratings", tags=["ratings"])
api_router.include_router(watchlist.router, prefix="/watchlist", tags=["watchlist"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])