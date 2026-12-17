import logging

from api.models import Note
from api.repositories.notes import NoteRepository
from api.schemas import NoteCreate, NoteUpdate

logger = logging.getLogger(__name__)


class NoteNotFoundError(Exception):
    def __init__(self, note_id: int) -> None:
        super().__init__(f"Note with id {note_id} not found")


class NoteService:
    def __init__(self, note_repository: NoteRepository):
        self.note_repository = note_repository

    def get_note(self, note_id: int) -> Note:
        note = self.note_repository.get(note_id)
        if note is None:
            logger.warning("Note with id %d not found", note_id)
            raise NoteNotFoundError(note_id)
        logger.info("Note with id %d retrieved", note_id)
        return note

    def list_notes(self, expired: bool | None = None) -> list[Note]:
        if expired:
            expired_notes = self.note_repository.get_expired()
            logger.info("Retrieved %d expired notes", len(expired_notes))
            return expired_notes
        notes = self.note_repository.get_all()
        logger.info("Retrieved %d notes", len(notes))
        return notes

    def create_note(self, note_create: NoteCreate) -> Note:
        note = Note(
            title=note_create.title,
            content=note_create.content,
            completed=False,
            deadline=note_create.deadline,
        )
        created_note = self.note_repository.create(note)
        logger.info("Note with id %d created", created_note.id)
        return created_note

    def update_note(self, note_id: int, note_update: NoteUpdate) -> Note:
        note = self.get_note(note_id)
        for field, value in note_update.items():
            setattr(note, field, value)
        updated_note = self.note_repository.update(note)
        logger.info("Note with id %d updated", note_id)
        return updated_note

    def delete_note(self, note_id: int) -> None:
        note = self.get_note(note_id)
        self.note_repository.delete(note)
        logger.info("Note with id %d deleted", note_id)

    def complete_note(self, note_id: int) -> Note:
        note = self.get_note(note_id)
        note.mark_complete()
        completed_note = self.note_repository.update(note)
        logger.info("Note with id %d marked as complete", note_id)
        return completed_note
