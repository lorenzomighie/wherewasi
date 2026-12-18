from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, ForeignKey, Float, UniqueConstraint, CheckConstraint
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=True) # nullable=True to support OIDC users without local password
    full_name = Column(String(100))
    is_active = Column(Boolean, default=True)
    role = Column(String(20), nullable=False, default="user", server_default="user")


    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    identities = relationship(
        "UserIdentity",
        back_populates="user"
    )

# per funzionalità futura es. usare provider come google o github
class UserIdentity(Base):
    __tablename__ = "user_identities"

    __table_args__ = (
            UniqueConstraint("provider", "provider_user_id", name="uq_provider_provider_user_id"),
        )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    provider = Column(String(50), nullable=False)  # e.g., "google", "facebook"
    provider_user_id = Column(String(100), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="identities")

class Media(Base):
    __tablename__ = "media"

    id = Column(Integer, primary_key=True, index=True)

    source = Column(String(50), nullable=False)
    external_id = Column(String(100), nullable=False)
    media_type = Column(String(50), nullable=False)

    title = Column(String(255), nullable=False)
    original_title = Column(String(255))
    overview = Column(Text)
    poster_path = Column(String(255))  # percorso immagine

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class UserRating(Base):
    __tablename__ = "user_ratings"

    __table_args__ = (
        UniqueConstraint("user_id", "media_id", name="uq_user_media_rating"),
    )
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    media_id = Column(Integer, ForeignKey("media.id"), nullable=False)
    rating = Column(Float, nullable=False)  # 0.0 to 10.0
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User")
    media = relationship("Media")


class WatchlistItem(Base):
    __tablename__ = "watchlist_items"

    __table_args__ = (
        UniqueConstraint("user_id", "media_id", name="uq_user_media_watchlist"),
        CheckConstraint(
            "status IN ('want_to_watch', 'watching', 'completed', 'dropped')",
            name="ck_watchlist_status"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    media_id = Column(Integer, ForeignKey("media.id"), nullable=False)
    status = Column(String(50), default="want_to_watch")  # want_to_watch, watching, completed, dropped
    priority = Column(Integer, default=0)  # 0=low, 1=medium, 2=high, 3=ultrahigh
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User")
    media = relationship("Media")


# class UserAnnotation(Base):
#     __tablename__ = "user_annotations"
    
#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
#     media_id = Column(Integer, ForeignKey("media.id"), nullable=False)
#     title = Column(String(255))
#     content = Column(Text, nullable=False)
#     is_public = Column(Boolean, default=False)
#     created_at = Column(DateTime, default=datetime.utcnow)
#     updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
#     # Relationships
#     user = relationship("User")
#     media = relationship("Media")