from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from settings import Settings

settings = Settings()


engine = create_engine(
    f"postgresql+psycopg2://postgres:{settings.password_db}@{settings.host}/{settings.name_db}"
)
Session = sessionmaker(engine)


def get_db_session() -> Session:
    return Session
