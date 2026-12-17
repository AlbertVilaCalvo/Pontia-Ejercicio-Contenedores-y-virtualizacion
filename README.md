# Ejercicio Contenedores y Virtualización

Actividad final del módulo 3.

Run the app locally:

```shell
cp .env.example .env
# Modify the values in .env as needed

# Start all services
docker compose up --build

# View service status
docker compose ps

# Stop everything, but keep the database data
docker compose down
# Stop everything and discard the database data
docker compose down --volumes
```

Open http://localhost:8080/docs in your browser.
