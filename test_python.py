from datetime import date, timedelta

import requests

# To run the tests, start the FastAPI server:
# uv run fastapi dev
# Then run this script:
# uv run test_python.py

BASE_URL = "http://127.0.0.1:8000"


def test_get_all_notes() -> None:
    response = requests.get(f"{BASE_URL}/notes")
    assert response.status_code == 200
    notes = response.json()
    assert isinstance(notes, list)
    for note in notes:
        assert "id" in note
        assert "title" in note
        assert "content" in note
        assert "completed" in note


def create_note_with_deadline(title: str, deadline: str | None) -> dict:
    payload = {
        "title": title,
        "content": "This is a test note.",
        "deadline": deadline,
    }
    response = requests.post(f"{BASE_URL}/notes", json=payload)
    assert response.status_code == 201
    return response.json()


def test_get_expired_notes() -> None:
    today = date.today()
    yesterday = today - timedelta(days=1)
    created_ids: list[int] = []
    try:
        expired = create_note_with_deadline(
            "Expired (due yesterday)", yesterday.isoformat()
        )
        created_ids.append(expired["id"])
        assert expired["deadline"] == yesterday.isoformat()
        due_today = create_note_with_deadline("Due today", today.isoformat())
        created_ids.append(due_today["id"])
        assert due_today["deadline"] == today.isoformat()
        no_deadline = create_note_with_deadline("No deadline", None)
        created_ids.append(no_deadline["id"])
        assert no_deadline["deadline"] is None

        response = requests.get(f"{BASE_URL}/notes?expired=true")
        assert response.status_code == 200
        notes = response.json()
        assert isinstance(notes, list)
        returned_ids = [note["id"] for note in notes]
        assert expired["id"] in returned_ids
        assert due_today["id"] not in returned_ids
        assert no_deadline["id"] not in returned_ids
        for note in notes:
            assert note.get("deadline") is not None
            assert note["deadline"] < today.isoformat()
    finally:
        # Clean up created notes after the test
        for note_id in created_ids:
            test_delete_note(note_id)


def test_get_note_by_id(note_id: int) -> None:
    response = requests.get(f"{BASE_URL}/notes/{note_id}")
    assert response.status_code == 200
    note = response.json()
    assert isinstance(note, dict)
    assert note["id"] == note_id
    assert "title" in note
    assert "content" in note
    assert "completed" in note


def test_get_note_not_found(note_id: int) -> None:
    response = requests.get(f"{BASE_URL}/notes/{note_id}")
    assert response.status_code == 404


def test_create_note() -> int:
    payload = {"title": "Test Note", "content": "This is a test note."}
    response = requests.post(f"{BASE_URL}/notes", json=payload)
    assert response.status_code == 201
    note = response.json()
    note_id = note["id"]
    assert isinstance(note_id, int)
    assert note["title"] == payload["title"]
    assert note["content"] == payload["content"]
    assert note["completed"] is False
    return note_id


def test_create_note_invalid_missing_title_content() -> None:
    payload = {"title": "", "content": ""}
    response = requests.post(f"{BASE_URL}/notes", json=payload)
    assert response.status_code == 422


def test_create_note_invalid_short_title_with_whitespace() -> None:
    payload = {"title": "  abc  ", "content": "This is a test note."}
    response = requests.post(f"{BASE_URL}/notes", json=payload)
    assert response.status_code == 422


def test_update_note(note_id: int) -> None:
    payload = {"completed": True}
    response = requests.patch(f"{BASE_URL}/notes/{note_id}", json=payload)
    assert response.status_code == 200
    note = response.json()
    assert note["id"] == note_id
    assert note["completed"] is True


def test_update_note_invalid_missing_title_content(note_id: int) -> None:
    payload = {"title": "", "content": ""}
    response = requests.patch(f"{BASE_URL}/notes/{note_id}", json=payload)
    assert response.status_code == 422


def test_update_note_invalid_invalid_date_format(note_id: int) -> None:
    payload = {
        "title": "A title",
        "content": "Some content",
        "deadline": "invalid-date",
    }
    response = requests.patch(f"{BASE_URL}/notes/{note_id}", json=payload)
    assert response.status_code == 422


def test_delete_note(note_id: int) -> None:
    response = requests.delete(f"{BASE_URL}/notes/{note_id}")
    assert response.status_code == 200
    assert response.json()["ok"] is True


def test_complete_note(note_id: int) -> None:
    response = requests.post(f"{BASE_URL}/notes/{note_id}/complete")
    assert response.status_code == 200
    note = response.json()
    assert note["id"] == note_id
    assert note["completed"] is True


def main() -> None:
    note_id = test_create_note()
    try:
        test_get_all_notes()
        test_get_expired_notes()
        test_get_note_by_id(note_id)
        test_create_note_invalid_missing_title_content()
        test_create_note_invalid_short_title_with_whitespace()
        test_update_note(note_id)
        test_update_note_invalid_missing_title_content(note_id)
        test_update_note_invalid_invalid_date_format(note_id)
        test_complete_note(note_id)
    finally:
        test_delete_note(note_id)
    test_get_note_not_found(note_id)


if __name__ == "__main__":
    main()
