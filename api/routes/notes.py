from typing import Annotated, Literal, TypedDict

from fastapi import APIRouter, Body, Depends, HTTPException, Query, status
from pydantic import BaseModel, Field

from api.database import SessionDep
from api.models import Note
from api.repositories.notes import NoteRepository
from api.schemas import NoteCreate, NoteUpdate
from api.services.notes import NoteNotFoundError, NoteService

router = APIRouter()


def get_note_service(session: SessionDep) -> NoteService:
    repository = NoteRepository(session)
    return NoteService(repository)


NoteServiceDep = Annotated[NoteService, Depends(get_note_service)]


class FilterParams(BaseModel):
    expired: bool | None = Field(
        default=None,
        description="Filter notes that are expired as of the given date",
    )


@router.get("/notes")
def get_notes(
    service: NoteServiceDep, filter_query: Annotated[FilterParams, Query()]
) -> list[Note]:
    return service.list_notes(expired=filter_query.expired)


@router.get("/notes/{note_id}")
def get_note(note_id: int, service: NoteServiceDep) -> Note:
    try:
        return service.get_note(note_id)
    except NoteNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/notes", status_code=status.HTTP_201_CREATED)
def create_note(note_create: NoteCreate, service: NoteServiceDep) -> Note:
    return service.create_note(note_create)


@router.patch("/notes/{note_id}")
def update_note(
    note_id: int,
    note_update: Annotated[NoteUpdate, Body()],
    service: NoteServiceDep,
) -> Note:
    if not note_update:
        raise HTTPException(
            status_code=422, detail="At least one field must be provided"
        )
    try:
        return service.update_note(note_id, note_update)
    except NoteNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


class NoteDeleteResponse(TypedDict):
    ok: Literal[True]


@router.delete("/notes/{note_id}")
def delete_note(note_id: int, service: NoteServiceDep) -> NoteDeleteResponse:
    try:
        service.delete_note(note_id)
        return {"ok": True}
    except NoteNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/notes/{note_id}/complete")
def complete_note(note_id: int, service: NoteServiceDep) -> Note:
    try:
        return service.complete_note(note_id)
    except NoteNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
