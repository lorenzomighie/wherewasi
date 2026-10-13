from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.models import User # Il modello SQLAlchemy (Tabella)
from typing import List
from app.schemas.schemas import UserCreate, UserResponse  # Lo schema Pydantic
from app.core.security import hash_password

class UserService:

    @staticmethod
    async def create_user(db: AsyncSession, user_data: UserCreate) -> User:
        # check se username/email esistono già nel DB
        query = select(User).where(
            (User.username == user_data.username) |
            (User.email == user_data.email)
        )
        result = await db.execute(query)
        existing_user = result.scalar_one_or_none()

        if existing_user: # TODO aggiungere un eccezione custom es 409 conflict
            raise ValueError("Username or email already exists")
        
        # Trasformiamo la password in un hash prima di salvarla 
        print("PASSWORD:", repr(user_data.password))
        print("LENGTH:", len(user_data.password))
        print("BYTES:", len(user_data.password.encode("utf-8")))
        hashed_password = hash_password(user_data.password)

        # creare il nuovo utente nel DB
        new_user = User(
            username=user_data.username, 
            email=user_data.email, 
            full_name=user_data.full_name, 
            hashed_password=hashed_password
        )
        # il db (AsyncSession) è l'oggetto SqlAlchemy per interagire con il database
        db.add(new_user) # SQLAlchemy vede che created_at non è stato specificato e applica datetime.utcnow()
        await db.commit()  # qui confermiamo le modifiche al database
        await db.refresh(new_user) # qui va al db e aggiorna l'oggetto python con i valori effettivi del db (es. id)
        return new_user

    @staticmethod
    async def get_user_by_id(db: AsyncSession, user_id: int) -> User:
        # check se username/email esistono già nel DB
        query = select(User).where(
            (User.id == user_id) 
        )
        result = await db.execute(query)
        user = result.scalar_one_or_none()

        return user

    @staticmethod
    async def get_users(db: AsyncSession) -> List[User]:
        query = select(User)
        result = await db.execute(query)
        users = result.scalars().all()

        return users
