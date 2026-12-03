from datetime import date
from typing import Annotated, TypedDict

from pydantic import BaseModel, Field

from api.models import MIN_NOTE_TEXT_LENGTH


class NoteCreate(BaseModel):
    title: str = Field(min_length=MIN_NOTE_TEXT_LENGTH)
    content: str = Field(min_length=MIN_NOTE_TEXT_LENGTH)
    deadline: date | None = None

class NoteUpdate(TypedDict, total=False):
    title: Annotated[str, Field(min_length=MIN_NOTE_TEXT_LENGTH)]
    content: Annotated[str, Field(min_length=MIN_NOTE_TEXT_LENGTH)]
    completed: bool
    deadline: date | None
