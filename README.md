# Ejercicio Programación Avanzada

Actividad final del módulo 2.

## How to run

Install dependencies:

```shell
uv init
```

Run the FastAPI server:

```shell
uv run fastapi dev
```

Open `http://127.0.0.1:8000/docs` to view the Swagger UI documentation.

To run the tests, start the FastAPI server and then run the test script:

```shell
uv run fastapi dev
uv run test_python.py
```

Format:

```shell
uv run ruff format
```

Lint:

```shell
uv run ruff check
```

## Endpoints

- **GET /notes**: Retrieve a list of notes, optionally filtered by expiration (`expired=true`).
- **GET /notes/{id}**: Retrieve a specific note by its ID.
- **POST /notes**: Create a new note with a title and content.
- **PATCH /notes/{id}**: Update an existing note's title, content, completed status or deadline.
- **DELETE /notes/{id}**: Delete a note by its ID.
