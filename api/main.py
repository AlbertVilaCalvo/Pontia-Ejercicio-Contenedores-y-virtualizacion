from datetime import date
from typing import Annotated, Literal, TypedDict

from fastapi import Body, Depends, FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field
from sqlmodel import Field as SQLField
from sqlmodel import Session, SQLModel, col, create_engine, select

# https://fastapi.tiangolo.com/tutorial/sql-databases

MIN_NOTE_TEXT_LENGTH = 4

class Note(SQLModel, table=True):
    id: int | None = SQLField(default=None, primary_key=True)
    title: str = SQLField(min_length=MIN_NOTE_TEXT_LENGTH)
    content: str = SQLField(min_length=MIN_NOTE_TEXT_LENGTH)
    completed: bool
    deadline: str | None = SQLField(default=None, index=True)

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


app = FastAPI()


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


class FilterParams(BaseModel):
    expired: bool | None = Field(default=None, description="Filter notes that are expired as of the given date")

@app.get("/notes")
def get_notes(
    session: SessionDep,
    filter_query: Annotated[FilterParams, Query()]
) -> list[Note]:
    if filter_query.expired:
        current_date = date.today().isoformat()
        notes = session.exec(
            select(Note)
            .where(col(Note.deadline) <= current_date)
            .limit(20)
        )
    else:
        notes = session.exec(select(Note).limit(20))
    return list(notes.all())


@app.get("/notes/{note_id}")
def get_note(
    note_id: int,
    session: SessionDep
) -> Note:
    note = session.get(Note, note_id)
    if not note:
        raise HTTPException(status_code=404, detail=f"Note with id {note_id} not found")
    return note


class NoteCreate(BaseModel):
    title: str = Field(min_length=MIN_NOTE_TEXT_LENGTH)
    content: str = Field(min_length=MIN_NOTE_TEXT_LENGTH)
    deadline: str | None = None

@app.post("/notes", status_code=status.HTTP_201_CREATED)
def create_note(
    note_create: NoteCreate,
    session: SessionDep
) -> Note:
    note = Note(
        title=note_create.title,
        content=note_create.content,
        completed=False,
        deadline=note_create.deadline
    )
    session.add(note)
    session.commit()
    session.refresh(note)
    return note


class NoteUpdate(TypedDict, total=False):
    title: Annotated[str, Field(min_length=MIN_NOTE_TEXT_LENGTH)]
    content: Annotated[str, Field(min_length=MIN_NOTE_TEXT_LENGTH)]
    completed: bool
    deadline: str | None

@app.patch("/notes/{note_id}")
def update_note(
    note_id: int,
    session: SessionDep,
    note_update: Annotated[NoteUpdate, Body()]
) -> Note:
    if not note_update:
        raise HTTPException(status_code=422, detail="At least one field must be provided")
    note_db = session.get(Note, note_id)
    if not note_db:
        raise HTTPException(status_code=404, detail=f"Note with id {note_id} not found")
    for key, value in note_update.items():
        setattr(note_db, key, value)
    session.add(note_db)
    session.commit()
    session.refresh(note_db)
    return note_db


class NoteDeleteResponse(TypedDict):
    ok: Literal[True]

@app.delete("/notes/{note_id}")
def delete_note(
    note_id: int,
    session: SessionDep,
) -> NoteDeleteResponse:
    note_db = session.get(Note, note_id)
    if not note_db:
        raise HTTPException(status_code=404, detail=f"Note with id {note_id} not found")
    session.delete(note_db)
    session.commit()
    return {"ok": True}
