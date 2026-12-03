from datetime import date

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

def test_get_expired_notes() -> None:
    response = requests.get(f"{BASE_URL}/notes?expired=true")
    assert response.status_code == 200
    notes = response.json()
    assert isinstance(notes, list)
    current_date = date.today().isoformat()
    for note in notes:
        assert "deadline" in note
        assert note["deadline"] < current_date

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
    payload = {"title": "A title", "content": "Some content", "deadline": "invalid-date"}
    response = requests.patch(f"{BASE_URL}/notes/{note_id}", json=payload)
    assert response.status_code == 422

def test_delete_note(note_id: int) -> None:
    response = requests.delete(f"{BASE_URL}/notes/{note_id}")
    assert response.status_code == 200
    assert response.json()["ok"] is True


def main() -> None:
    note_id = test_create_note()
    try:
        test_get_all_notes()
        test_get_expired_notes()
        test_get_note_by_id(note_id)
        test_create_note_invalid_missing_title_content()
        test_update_note(note_id)
        test_update_note_invalid_missing_title_content(note_id)
        test_update_note_invalid_invalid_date_format(note_id)
    finally:
        test_delete_note(note_id)
    test_get_note_not_found(note_id)


if __name__ == "__main__":
    main()
