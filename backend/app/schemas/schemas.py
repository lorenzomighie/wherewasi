from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# Media schemas
class MediaBase(BaseModel):
    tmdb_id: int
    media_type: str
    title: str
    original_title: Optional[str] = None
    overview: Optional[str] = None

class MediaCreate(MediaBase):
    pass

class MediaResponse(MediaBase):
    id: int
    poster_path: Optional[str] = None
    backdrop_path: Optional[str] = None
    release_date: Optional[str] = None
    genres: Optional[str] = None
    vote_average: Optional[int] = None
    vote_count: Optional[int] = None
    runtime: Optional[int] = None
    status: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# Rating schemas
class RatingBase(BaseModel):
    rating: float
    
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
class WatchlistBase(BaseModel):
    status: str = "want_to_watch"
    priority: int = 0

class WatchlistCreate(WatchlistBase):
    media_id: int

class WatchlistUpdate(BaseModel):
    status: Optional[str] = None
    priority: Optional[int] = None

class WatchlistResponse(WatchlistBase):
    id: int
    user_id: int
    media_id: int
    created_at: datetime
    media: Optional[MediaResponse] = None
    
    class Config:
        from_attributes = True