from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_db
from app.schemas.schemas import LoginRequest, LoginResponse
from typing import List
from app.services.auth_service import AuthService 

router = APIRouter()

@router.post("/login", response_model=LoginResponse)
async def login(
    login_request: LoginRequest,
    db: AsyncSession = Depends(get_db)
):
    try:
        return await AuthService.authenticate(db, login_request)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

# user di test:
# {
#   "username": "testino",
#   "email": "testino@google.com",
#   "full_name": "Testino Marzio",
#   "password": "creazy"
# }


# {
#   "username": "lorenzo",
#   "email": "lorenso@google.com",
#   "full_name": "Lorenzo Minchia",
#   "password": "admin"
# }



# TODO: integrazione OIDC