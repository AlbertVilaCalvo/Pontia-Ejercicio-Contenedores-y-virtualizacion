from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel, Field, field_validator, model_validator

app = FastAPI()

class FilterParams(BaseModel):
    deadline: str | None = Field(default=None, description="Deadline for the note in YYYY-MM-DD format")

@app.get("/notes")
def get_notes(filter_query: Annotated[FilterParams, Query()]) -> list[dict]:
    return [{"id": 1, "title": "Note 1"}, {"id": 2, "title": "Note 2"}]

@app.get("/notes/{note_id}")
def get_note(note_id: int) -> dict:
    return {"id": note_id, "title": f"Note {note_id}"}

@app.post("/notes")
def create_note(title: str, content: str, deadline: str) -> dict:
    note_id = 3 # TODO
    return {
        "id": note_id,
        "title": title,
        "content": content,
        "completed": False,
        "deadline": deadline
    }

class NoteUpdate(BaseModel):
    title: str | None = None
    content: str | None = None
    completed: bool | None = None
    deadline: str | None = None

    # The fields "title", "content", "completed" may be omitted but cannot
    # be null. "deadline" null is accepted (unsets the deadline).
    @field_validator("title", "content", "completed")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError(f"Field {cls.__name__} cannot be null")
        return value

    @model_validator(mode="after")
    def require_at_least_one_field(self) -> NoteUpdate:
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")
        return self

@app.patch("/notes/{note_id}")
def update_note(note_id: int, note_update: NoteUpdate) -> dict:
    return {
        "id": note_id,
        "title": note_update.title,
        "content": note_update.content,
        "completed": note_update.completed,
        "deadline": note_update.deadline
    }
