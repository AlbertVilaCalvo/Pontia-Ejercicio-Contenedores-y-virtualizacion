from datetime import date

from sqlmodel import Field as SQLField
from sqlmodel import SQLModel

MIN_NOTE_TEXT_LENGTH = 4


class Note(SQLModel, table=True):
    id: int | None = SQLField(default=None, primary_key=True)
    title: str = SQLField(min_length=MIN_NOTE_TEXT_LENGTH)
    content: str = SQLField(min_length=MIN_NOTE_TEXT_LENGTH)
    completed: bool
    deadline: date | None = SQLField(default=None, index=True)

    def is_expired(self) -> bool:
        if self.deadline is None:
            return False
        return self.deadline < date.today()

    def mark_complete(self) -> None:
        self.completed = True

    def mark_incomplete(self) -> None:
        self.completed = False
