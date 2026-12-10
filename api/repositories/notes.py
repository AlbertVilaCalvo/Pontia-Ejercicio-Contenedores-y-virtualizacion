from datetime import date

from sqlmodel import Session, col, select

from api.models import Note


class NoteRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get(self, note_id: int) -> Note | None:
        return self.session.get(Note, note_id)

    def get_all(self, limit: int = 20) -> list[Note]:
        return list(self.session.exec(select(Note).limit(limit)))

    def get_expired(self, limit: int = 20) -> list[Note]:
        current_date = date.today()
        return list(
            self.session.exec(
                select(Note).where(col(Note.deadline) < current_date).limit(limit)
            )
        )

    def create(self, note: Note) -> Note:
        self.session.add(note)
        self.session.commit()
        self.session.refresh(note)
        return note

    def update(self, note: Note) -> Note:
        self.session.add(note)
        self.session.commit()
        self.session.refresh(note)
        return note

    def delete(self, note: Note) -> None:
        self.session.delete(note)
        self.session.commit()
