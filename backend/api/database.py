import os
from typing import Annotated

from fastapi import Depends
from sqlalchemy.engine.url import URL
from sqlmodel import Session, SQLModel, create_engine

# https://fastapi.tiangolo.com/tutorial/sql-databases
# https://docs.sqlalchemy.org/en/20/dialects/postgresql.html#module-sqlalchemy.dialects.postgresql.psycopg

POSTGRES_DB = os.getenv("POSTGRES_DB")
if not POSTGRES_DB:
    raise ValueError("POSTGRES_DB environment variable is not set")
POSTGRES_USER = os.getenv("POSTGRES_USER")
if not POSTGRES_USER:
    raise ValueError("POSTGRES_USER environment variable is not set")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
if not POSTGRES_PASSWORD:
    raise ValueError("POSTGRES_PASSWORD environment variable is not set")
POSTGRES_HOST = os.getenv("POSTGRES_HOST")
if not POSTGRES_HOST:
    raise ValueError("POSTGRES_HOST environment variable is not set")

# postgresql+psycopg://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:5432/{POSTGRES_DB}
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=POSTGRES_USER,
    password=POSTGRES_PASSWORD,
    host=POSTGRES_HOST,
    port=5432,
    database=POSTGRES_DB,
)

engine = create_engine(DATABASE_URL)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
