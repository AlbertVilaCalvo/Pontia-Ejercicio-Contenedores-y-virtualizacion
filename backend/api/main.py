import logging

from fastapi import FastAPI

from api.database import create_db_and_tables
from api.routes.notes import router as notes_router

# https://docs.python.org/3/howto/logging.html
# https://docs.python.org/3/library/logging.html#logging.basicConfig
# Levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


app = FastAPI()
app.include_router(notes_router)


@app.on_event("startup")
def on_startup():
    logger.info("Initializing database tables...")
    create_db_and_tables()
    logger.info("Database tables ready")
