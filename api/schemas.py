from datetime import date
from typing import Annotated, TypedDict

from pydantic import BaseModel, Field, StringConstraints

from api.models import MIN_NOTE_TEXT_LENGTH

# Trims leading and trailing whitespace and enforces a minimum length
# " abc " -> "abc", rejected with 422
# " abcd " -> "abcd", accepted
NoteText = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=MIN_NOTE_TEXT_LENGTH),
]


class NoteCreate(BaseModel):
    title: NoteText
    content: NoteText
    deadline: date | None = None


class NoteUpdate(TypedDict, total=False):
    title: NoteText
    content: NoteText
    completed: bool
    deadline: date | None
