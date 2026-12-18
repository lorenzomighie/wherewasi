from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.models import WatchlistItem 
from app.schemas.schemas import WatchlistCreate
from sqlalchemy.orm import selectinload

class WatchlistService:
    @staticmethod
    async def create_or_update_item(
        db: AsyncSession,
        watchlist_data: WatchlistCreate,
        user_id: int
    ) -> WatchlistItem:

        query = (
            select(WatchlistItem)
            .options(selectinload(WatchlistItem.media))  # "Quando recuperi i WatchlistItem, carica anche la relazione media."
            .where(
                WatchlistItem.user_id == user_id,
                WatchlistItem.media_id == watchlist_data.media_id
            )
        )

        # perché il select inload e il ricaricamento dopo ? Altrimenti l'Async call arriva su un punto inaspettato

        # query
        #   ↓
        # watchlist_item
        #   ↓
        # Pydantic
        #   ↓
        # watchlist_item.media
        #   ↓
        # "aspetta, devo fare una query..."
        #   ↓
        # 💥 MissingGreenlet

        result = await db.execute(query)
        existing_watchlist = result.scalar_one_or_none()

        if existing_watchlist:
            existing_watchlist.status = watchlist_data.status
            existing_watchlist.priority = watchlist_data.priority

            await db.commit()

            return existing_watchlist

        new_watchlist = WatchlistItem(
            user_id=user_id,
            media_id=watchlist_data.media_id,
            status=watchlist_data.status,
            priority=watchlist_data.priority
        )

        db.add(new_watchlist)
        await db.commit()

        # Nel nuovo oggetto serve caricare il media
        result = await db.execute(
            select(WatchlistItem)
            .options(selectinload(WatchlistItem.media))
            .where(WatchlistItem.id == new_watchlist.id)
        )

        return result.scalar_one()

    @staticmethod
    async def get_user_watchlist(db: AsyncSession, user_id: int) -> list[WatchlistItem]:
        # Semplice query per recuperare i voti di un utente
        query = select(WatchlistItem).options(selectinload(WatchlistItem.media)).where(WatchlistItem.user_id == user_id)
        result = await db.execute(query)
        return result.scalars().all()


    @staticmethod
    async def get_all_items(db: AsyncSession):
        result = await db.execute(
            select(WatchlistItem)
            .options(selectinload(WatchlistItem.media))
        )
        return result.scalars().all()


    @staticmethod
    async def delete_item(
        db: AsyncSession,
        item_id: int,
        user_id: int,
        is_admin: bool = False
    ) -> bool:
        query = select(WatchlistItem).where(
            WatchlistItem.id == item_id
        )

        if not is_admin:
            query = query.where(
                WatchlistItem.user_id == user_id
            )

        result = await db.execute(query)
        item = result.scalar_one_or_none()

        if item is None:
            return False

        await db.delete(item)
        await db.commit()

        return True


    @staticmethod
    async def get_item(
        db: AsyncSession,
        item_id: int,
        user_id: int,
        is_admin: bool = False
    ):
        query = (
            select(WatchlistItem)
            .options(selectinload(WatchlistItem.media))
            .where(WatchlistItem.id == item_id)
        )

        if not is_admin:
            query = query.where(WatchlistItem.user_id == user_id)

        result = await db.execute(query)
        return result.scalar_one_or_none()