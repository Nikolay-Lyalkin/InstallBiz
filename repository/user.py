from sqlalchemy import insert, select, update
from sqlalchemy.orm import Session

from database.models import User
from exceptions import UserNotFound
from services.user import UserService


class UserRepository:

    def __init__(self, db_session: Session):
        self.db_session = db_session

    def get_user(self, user_id: int) -> User:
        query = select(User).where(User.id == user_id)
        with self.db_session as session:
            user = session.execute(query).scalars().one_or_none()

        return user

    def create_user(self, username: str, password: str) -> User | str:
        """Создание пользователя"""

        checking_user_query = select(User).where(User.username == username)

        with self.db_session as session:
            checking_user = session.execute(checking_user_query).scalars().one_or_none()

            if not checking_user:

                query = (
                    insert(User)
                    .values(username=username, password=password)
                    .returning(User.id)
                )
                user_id: int = session.execute(query).scalar()
                access_token = UserService.generate_access_token(user_id)
                session.execute(
                    update(User)
                    .where(User.username == username, User.password == password)
                    .values(access_token=access_token)
                )
                session.commit()

                return self.get_user(user_id)
            elif checking_user:
                return "Пользователь с таким именем уже существует"

    def login_user(self, username: str, password: str) -> User:
        """Авторизация пользователя"""

        query = select(User).where(User.username == username, User.password == password)

        with self.db_session as session:
            user = session.execute(query).scalars().one_or_none()

            if user:
                return user
            elif not user:
                raise UserNotFound
