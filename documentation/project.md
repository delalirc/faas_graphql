# faas_graphql — project notes

**Purpose:** a minimal reference service showing how to mount a GraphQL API (Strawberry) inside the
FAAS FastAPI conventions established by `faas_template` — same `app/config`, `app/api`, `app/mapping`,
`app/utils`, `app/tests` layout, plus a new `app/graphql` module for the schema/resolvers/store.

**Deliberately simplified relative to faas_template:**

- No database (SQLAlchemy/Alembic/Postgres) — the GraphQL example uses an in-memory "books" store in
  `app/graphql/store.py`. `HealthResponse.database` is therefore always `null`.
- No AWS integration (Secrets Manager, S3, Lambda/Mangum, LocalStack, Datadog) — config comes straight
  from environment variables (`app/config/__init__.py`), and the service runs as a plain Uvicorn/Docker
  container rather than a Lambda.
- No `migrations/`, `initdb/`, or `app/services/` — nothing here needs them.

**Kept from faas_template, unchanged in spirit:**

- FastAPI app factory (`app/config/fastapi_app.py`) with the OpenAPI-override-from-`swagger.yaml` pattern.
- `LoggingMiddleware` + global exception handlers (`app/utils/middleware/`).
- Structured `ServiceLogger` (`app/utils/logging/logger.py`).
- Standard `/info`, `/version`, `/health`, `/openapi` endpoints under a single service prefix
  (`/faas-graphql`), same shape/health contract as every other FAAS service.
- Docker/Compose/pytest layout (`Dockerfile`, `Dockerfile.dev`, `Dockerfile.test`, `docker-compose*.yml`,
  `pytest.ini`, `example.env`/`test.env`).

**If this graduates from an example to a real service:** wire a real datastore behind `app/graphql/store.py`
(e.g. SQLAlchemy models + a repository layer), and reintroduce whichever of the dropped pieces above the
new use case actually needs — don't bring them back speculatively.
