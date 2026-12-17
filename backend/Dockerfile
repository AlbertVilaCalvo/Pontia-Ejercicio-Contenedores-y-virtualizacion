FROM python:3.14-slim-trixie

# From https://github.com/astral-sh/uv-docker-example/blob/593da3bb16d207d5d08038e53c0d0d6f615512d5/Dockerfile
# Setup a non-root user
RUN groupadd --system --gid 999 nonroot \
 && useradd --system --gid 999 --uid 999 --create-home nonroot

# From https://docs.astral.sh/uv/guides/integration/docker/#installing-uv
COPY --from=ghcr.io/astral-sh/uv:0.13.17 /uv /uvx /bin/

WORKDIR /app

COPY uv.lock pyproject.toml ./

# --no-dev excludes ruff
# --locked requires that the lockfile is up-to-date
RUN uv sync --no-dev --locked

COPY ./api ./api

EXPOSE 8080

# Use the non-root user to run our application.
# We create the user early, install as root and switch just before CMD.
# The app can read /app but not modify its own code or packages.
USER nonroot

# uv run syncs the environment again before running, and includes development
# dependencies by default (ruff), so we use --no-sync to avoid installing them
# in the container.
CMD ["uv", "run", "--no-sync", "fastapi", "run", "--host", "0.0.0.0", "--port", "8080"]
