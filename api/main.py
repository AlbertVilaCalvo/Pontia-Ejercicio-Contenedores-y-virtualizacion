from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def get_notes() -> list[dict]:
    return [{"id": 1, "title": "Note 1"}, {"id": 2, "title": "Note 2"}]
