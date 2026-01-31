from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from models import Base, Question
from seed_data import seed_questions


DATABASE_URL = "sqlite:///app.db"

engine = create_engine(DATABASE_URL, echo=False, future=True)


@event.listens_for(engine, "connect")
def enable_sqlite_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON;")
    cursor.close()


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    future=True,
)


def init_db() -> None:
    """
    Create tables if missing and seed initial data if needed.
    """
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as session:
        has_data = session.query(Question).first() is not None

        if not has_data:
            seed_questions(session)
            session.commit()
