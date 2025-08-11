from typing import Annotated

from fastapi import Depends, HTTPException, Security, security

from database.database import get_db_session
from exceptions import TokenExpired
from repository.user import UserRepository
from services.user import UserService


def get_user_repository() -> UserRepository:
    db_session = get_db_session()
    return UserRepository(db_session())


def get_user_service() -> UserService:
    return UserService()


reusable_oauth2 = security.HTTPBearer()


def get_request_user_id(
    user_service: Annotated[UserService, Depends(get_user_service)],
    token: security.http.HTTPAuthorizationCredentials = Security(reusable_oauth2),
) -> int:
    """Аутентификацию пользователя через JWT-токен"""

    try:
        user_id = user_service.get_user_id_from_access_token(token.credentials)
    except TokenExpired as e:
        raise HTTPException(status_code=401, detail=e.detail)
    return user_id
