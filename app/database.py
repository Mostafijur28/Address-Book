from sqlmodel import SQLModel, create_engine, Session
import logging

logger = logging.getLogger("addressbook")

DATABASE_URL = "sqlite:///./addresses.db"

engine = create_engine(
    DATABASE_URL, echo=False, connect_args={"check_same_thread": False}
)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
    logger.info("SQLite DB initialized.")


def get_session():
    with Session(engine) as session:
        yield session
