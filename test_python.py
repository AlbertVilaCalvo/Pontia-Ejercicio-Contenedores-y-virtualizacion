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

def test_get_note_by_id() -> None:
    response = requests.get(f"{BASE_URL}/notes/1")
    assert response.status_code == 200
    note = response.json()
    assert isinstance(note, dict)
    assert "id" in note
    assert "title" in note
    assert "content" in note
    assert "completed" in note

def test_get_note_not_found() -> None:
    response = requests.get(f"{BASE_URL}/notes/99999")
    assert response.status_code == 404

def test_create_note() -> None:
    payload = {"title": "Test Note", "content": "This is a test note."}
    response = requests.post(f"{BASE_URL}/notes", json=payload)
    assert response.status_code == 201
    note = response.json()
    assert "id" in note
    assert "title" in note
    assert "content" in note
    assert "completed" in note

def test_create_note_invalid_missing_title_content() -> None:
    payload = {"title": "", "content": ""}
    response = requests.post(f"{BASE_URL}/notes", json=payload)
    assert response.status_code == 422

def test_update_note() -> None:
    payload = {"completed": True}
    response = requests.patch(f"{BASE_URL}/notes/1", json=payload)
    assert response.status_code == 200
    note = response.json()
    assert "id" in note
    assert "completed" in note
    assert note["completed"] is True

def test_update_note_invalid_missing_title_content() -> None:
    payload = {"title": "", "content": ""}
    response = requests.patch(f"{BASE_URL}/notes/1", json=payload)
    assert response.status_code == 422

def test_update_note_invalid_invalid_date_format() -> None:
    payload = {"title": "A title", "content": "Some content", "deadline": "invalid-date"}
    response = requests.patch(f"{BASE_URL}/notes/1", json=payload)
    assert response.status_code == 422

def test_delete_note() -> None:
    response = requests.delete(f"{BASE_URL}/notes/4")
    assert response.status_code == 200 or response.status_code == 404
    if response.status_code == 200:
        note = response.json()
        assert "ok" in note
        assert note["ok"] is True


test_get_all_notes()
test_get_expired_notes()
test_get_note_by_id()
test_create_note()
test_create_note_invalid_missing_title_content()
test_update_note()
test_update_note_invalid_missing_title_content()
test_update_note_invalid_invalid_date_format()
test_delete_note()
