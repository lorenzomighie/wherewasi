from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


# User schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr
    full_name: Optional[str] = None

# post su user
class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    is_active: Optional[bool] = None

# get su user
class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config: # TODO: capire
        from_attributes = True

# Media schemas
# class MediaBase(BaseModel):
#     media_type: str
#     title: str
#     original_title: Optional[str] = None
#     overview: Optional[str] = None
#     poster_path: Optional[str] = None

class MediaCreate(BaseModel):
    source: str
    external_id: str
    media_type: str

class MediaResponse(BaseModel):
    id: int
    source: str
    external_id: str
    media_type: str
    title: str
    original_title: Optional[str] = None
    overview: Optional[str] = None
    poster_path: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class MediaSearchResult(BaseModel): # un singolo risultato trovato presso il provider
    source: str
    external_id: str
    media_type: str
    title: str
    original_title: str | None = None
    overview: str | None = None
    poster_path: str | None = None


class MediaSearchResponse(BaseModel):  # intera risposta, con i metadati della paginazione e la lista dei risultati
    page: int
    total_pages: int
    total_results: int
    results: list[MediaSearchResult]

# Rating schemas
class RatingBase(BaseModel):
    rating: float = Field(ge=0, le=10)
    
class RatingCreate(RatingBase):
    media_id: int

class RatingUpdate(BaseModel):
    rating: Optional[float] = None

class RatingResponse(RatingBase):
    id: int
    user_id: int
    media_id: int
    created_at: datetime

    # "Caro framework, quando ricevi un oggetto che non è un dizionario standard, ma è un modello di un ORM (come SQLAlchemy), non andare in panico. Cerca di leggere i dati all'interno dei suoi attributi."
    class Config:
        from_attributes = True

# Annotation schemas
class AnnotationBase(BaseModel):
    title: Optional[str] = None
    content: str
    is_public: bool = False

class AnnotationCreate(AnnotationBase):
    media_id: int

class AnnotationUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    is_public: Optional[bool] = None

class AnnotationResponse(AnnotationBase):
    id: int
    user_id: int
    media_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Watchlist schemas
class WatchlistStatus(str, Enum):
    WANT_TO_WATCH = "want_to_watch"
    WATCHING = "watching"
    COMPLETED = "completed"
    DROPPED = "dropped"

class WatchlistBase(BaseModel):
    status: WatchlistStatus = WatchlistStatus.WANT_TO_WATCH
    priority: int = Field(default=0, ge=0, le=3)

class WatchlistCreate(WatchlistBase):
    media_id: int

class WatchlistUpdate(BaseModel):
    status: Optional[WatchlistStatus] = None
    priority: Optional[int] = Field(default=None, ge=0, le=3)

class WatchlistResponse(WatchlistBase):
    id: int
    user_id: int
    media_id: int
    created_at: datetime
    media: Optional[MediaResponse] = None  # implica diusare selectinload per caricare la relazione media
    
    class Config:
        from_attributes = True