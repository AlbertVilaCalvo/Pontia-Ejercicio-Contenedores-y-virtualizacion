from fastapi import FastAPI

from api.database import create_db_and_tables
from api.routes.notes import router as notes_router

app = FastAPI()
app.include_router(notes_router)


@app.on_event("startup")
def on_startup():
    create_db_and_tables()
