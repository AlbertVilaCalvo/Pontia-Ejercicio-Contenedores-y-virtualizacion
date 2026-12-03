from typing import Annotated, TypedDict

from fastapi import Body, FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field

app = FastAPI()

class FilterParams(BaseModel):
    deadline: str | None = Field(default=None, description="Deadline for the note in YYYY-MM-DD format")

@app.get("/notes")
def get_notes(filter_query: Annotated[FilterParams, Query()]) -> list[dict]:
    return [{"id": 1, "title": "Note 1"}, {"id": 2, "title": "Note 2"}]

@app.get("/notes/{note_id}")
def get_note(note_id: int) -> dict:
    return {"id": note_id, "title": f"Note {note_id}"}

class NoteCreate(BaseModel):
    title: str
    content: str
    deadline: str | None = None

@app.post("/notes", status_code=status.HTTP_201_CREATED)
def create_note(note: NoteCreate) -> dict:
    note_id = 3 # TODO
    return {
        "id": note_id,
        "title": note.title,
        "content": note.content,
        "completed": False,
        "deadline": note.deadline
    }

class NoteUpdate(TypedDict, total=False):
    title: str
    content: str
    completed: bool
    deadline: str | None

@app.patch("/notes/{note_id}")
def update_note(note_id: int, note_update: Annotated[NoteUpdate, Body()]) -> dict:
    if not note_update:
        raise HTTPException(status_code=422, detail="At least one field must be provided")
    return {
        "id": note_id,
        "title": "TODO",
        "content": "TODO",
        "completed": True,
        "deadline": None
    }
