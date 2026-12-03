from typing import Annotated, TypedDict

from fastapi import Body, FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field

app = FastAPI()

class Note(BaseModel):
    id: int
    title: str
    content: str
    completed: bool
    deadline: str | None

class FilterParams(BaseModel):
    deadline: str | None = Field(default=None, description="Deadline for the note in YYYY-MM-DD format")

@app.get("/notes")
def get_notes(filter_query: Annotated[FilterParams, Query()]) -> list[Note]:
    return [
        Note(
            id=1,
            title="Note 1",
            content="TODO",
            completed=False,
            deadline=None,
        ),
        Note(
            id=2,
            title="Note 2",
            content="TODO",
            completed=False,
            deadline=None,
        ),
    ]

@app.get("/notes/{note_id}")
def get_note(note_id: int) -> Note:
    return Note(
        id=note_id,
        title=f"Note {note_id}",
        content="TODO",
        completed=False,
        deadline=None
    )

class NoteCreate(BaseModel):
    title: str
    content: str
    deadline: str | None = None

@app.post("/notes", status_code=status.HTTP_201_CREATED)
def create_note(note: NoteCreate) -> Note:
    note_id = 3 # TODO
    return Note(
        id=note_id,
        title=note.title,
        content=note.content,
        completed=False,
        deadline=note.deadline
    )

class NoteUpdate(TypedDict, total=False):
    title: str
    content: str
    completed: bool
    deadline: str | None

@app.patch("/notes/{note_id}")
def update_note(note_id: int, note_update: Annotated[NoteUpdate, Body()]) -> Note:
    if not note_update:
        raise HTTPException(status_code=422, detail="At least one field must be provided")
    return Note(
        id=note_id,
        title="TODO",
        content="TODO",
        completed=True,
        deadline=None
    )
