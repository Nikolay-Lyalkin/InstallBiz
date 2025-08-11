from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from database.models import User
from dependency import get_user_repository
from exceptions import UserNotFound
from repository.user import UserRepository
from shemas.user import UserLoginOrCreate

router = APIRouter(prefix="/user")


@router.post("/create", response_model=None)
def create_user(
    user: UserLoginOrCreate,
    user_repository: Annotated[UserRepository, Depends(get_user_repository)],
) -> User:

    user = user_repository.create_user(user.username, user.password)
    return user


@router.post("/auth", response_model=None)
def auth_user(
    user: UserLoginOrCreate,
    user_repository: Annotated[UserRepository, Depends(get_user_repository)],
) -> User:
    try:
        user = user_repository.login_user(user.username, user.password)
    except UserNotFound as ex:
        raise HTTPException(status_code=404, detail=ex.detail)
    return user
