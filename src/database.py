from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Creates a local SQLite file named cooking_app.db in the backend folder
SQLALCHEMY_DATABASE_URL = "sqlite:///./cooking_app.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()