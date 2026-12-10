from api.models import Note
from api.repositories.notes import NoteRepository
from api.schemas import NoteCreate, NoteUpdate


class NoteNotFoundError(Exception):
    def __init__(self, note_id: int) -> None:
        super().__init__(f"Note with id {note_id} not found")


class NoteService:
    def __init__(self, note_repository: NoteRepository):
        self.note_repository = note_repository

    def get_note(self, note_id: int) -> Note:
        note = self.note_repository.get(note_id)
        if note is None:
            raise NoteNotFoundError(note_id)
        return note

    def list_notes(self, expired: bool | None = None) -> list[Note]:
        if expired:
            return self.note_repository.get_expired()
        return self.note_repository.get_all()

    def create_note(self, note_create: NoteCreate) -> Note:
        note = Note(
            title=note_create.title,
            content=note_create.content,
            completed=False,
            deadline=note_create.deadline,
        )
        return self.note_repository.create(note)

    def update_note(self, note_id: int, note_update: NoteUpdate) -> Note:
        note = self.get_note(note_id)
        for field, value in note_update.items():
            setattr(note, field, value)
        return self.note_repository.update(note)

    def delete_note(self, note_id: int) -> None:
        note = self.get_note(note_id)
        self.note_repository.delete(note)

    def complete_note(self, note_id: int) -> Note:
        note = self.get_note(note_id)
        note.mark_complete()
        return self.note_repository.update(note)
