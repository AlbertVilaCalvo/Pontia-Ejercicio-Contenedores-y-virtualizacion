from datetime import date
from typing import Annotated

from fastapi import Depends
from sqlmodel import Field as SQLField
from sqlmodel import Session, SQLModel, create_engine

# https://fastapi.tiangolo.com/tutorial/sql-databases

MIN_NOTE_TEXT_LENGTH = 4

class Note(SQLModel, table=True):
    id: int | None = SQLField(default=None, primary_key=True)
    title: str = SQLField(min_length=MIN_NOTE_TEXT_LENGTH)
    content: str = SQLField(min_length=MIN_NOTE_TEXT_LENGTH)
    completed: bool
    deadline: date | None = SQLField(default=None, index=True)

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]
