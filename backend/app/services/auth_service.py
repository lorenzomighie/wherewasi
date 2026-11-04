from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.models import User
from app.schemas.schemas import LoginRequest, LoginResponse
from app.core.security import verify_password, create_access_token

class AuthService:

    @staticmethod
    async def authenticate(db: AsyncSession, login_request: LoginRequest) -> LoginResponse:
        # check se dati di login corrispondono a un utente esistente
        query = select(User).where(
            (User.username == login_request.email)
        )
        result = await db.execute(query)
        user = result.scalar_one_or_none()

        # 2. Verifichiamo che esista e che abbia una password
        if not user:
            raise ValueError("Invalid user")
        elif not user.hashed_password:
            raise ValueError("Invalid credentials")
        elif not verify_password(
            login_request.password,
            user.hashed_password
        ):
            raise ValueError("Password incorrect")

        if not user.is_active:
            raise ValueError("Inactive user")
        
         # 4. Generiamo il token
        access_token = create_access_token(
            data={"sub": str(user.id)}
        )

        return LoginResponse(
            access_token=access_token,
            token_type="bearer"
        )