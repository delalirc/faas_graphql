# FAAS GraphQL Example

A simple FAAS-style service demonstrating a **GraphQL API** (via [Strawberry](https://strawberry.rocks/)) mounted
alongside the standard FAAS health/info/version endpoints. It follows the same folder conventions as
`faas_template` (`app/config`, `app/api`, `app/mapping`, `app/utils`, `app/tests`), with a new `app/graphql`
module holding the GraphQL types, in-memory store, and schema — and no database/AWS integration, to keep the
example minimal.

## Tech Stack

- **Framework**: FastAPI
- **GraphQL**: [strawberry-graphql](https://strawberry.rocks/) mounted via `strawberry.fastapi.GraphQLRouter`
- **Server**: Uvicorn (ASGI)
- **Logging**: Structured logging with context (same `ServiceLogger` pattern as `faas_template`)
- **Testing**: Pytest with coverage
- **Package management**: `uv`

## Project Structure

```
faas_graphql/
├── app/
│   ├── config/
│   │   ├── __init__.py       # SERVICE_NAME, VERSION, DESCRIPTION
│   │   └── fastapi_app.py    # FastAPI app factory
│   ├── api/
│   │   ├── endpoints/
│   │   │   ├── __init__.py   # mounts health + graphql routers under /faas-graphql
│   │   │   ├── health.py     # /info, /version, /health, /openapi
│   │   │   └── graphql.py    # mounts app.graphql.schema at /graphql
│   │   └── swagger/
│   │       └── swagger.yaml  # OpenAPI 3.0 specification
│   ├── graphql/
│   │   ├── types.py          # strawberry.type / strawberry.input definitions
│   │   ├── store.py          # in-memory "books" data store
│   │   └── schema.py         # Query + Mutation, strawberry.Schema
│   ├── mapping/
│   │   └── models/           # Pydantic response models (health, info, status)
│   ├── utils/
│   │   ├── logging/          # ServiceLogger
│   │   ├── middleware/       # request logging + exception handlers
│   │   └── misc/             # swagger loader, custom exceptions
│   └── tests/                # Pytest test suite
├── docker-compose.yml
├── docker-compose.test.yml
├── Dockerfile / Dockerfile.dev / Dockerfile.test
├── entrypoint.sh
├── pyproject.toml / uv.lock
└── example.env / test.env
```

## Quickstart

### Using uv

```bash
uv sync
cp example.env .env
source .env
uv run uvicorn app.config.fastapi_app:create_app --factory --reload --host 0.0.0.0 --port 9000
```

### Using Docker

```bash
cp example.env .env
# Convert export statements to KEY=VALUE for Docker Compose
sed -i '' 's/^export \([^=]*\)="\(.*\)"/\1=\2/' .env  # macOS
docker-compose up --build
```

## API Endpoints

All endpoints live under `/faas-graphql`:

- **`GET /faas-graphql/health`** — `{status, service, version, database}`. `database` is always `null` — this service has no database.
- **`GET /faas-graphql/info`** — service name, description, feature list.
- **`GET /faas-graphql/version`** — service name + version.
- **`GET /faas-graphql/openapi`** — the OpenAPI spec as JSON.
- **`POST /faas-graphql/graphql`** — the GraphQL endpoint. Open it in a browser for the interactive **GraphiQL** IDE.

### GraphQL example (books)

Query all books:

```graphql
{
  books {
    id
    title
    author
    publishedYear
  }
}
```

Look up one book:

```graphql
{
  book(id: 1) {
    title
    author
  }
}
```

Add a book:

```graphql
mutation {
  addBook(book: { title: "Dune Messiah", author: "Frank Herbert", publishedYear: 1969 }) {
    id
    title
  }
}
```

Delete a book:

```graphql
mutation {
  deleteBook(id: 2)
}
```

```bash
curl --location 'http://localhost:9000/faas-graphql/graphql' \
  --header 'Content-Type: application/json' \
  --data '{"query": "{ books { id title author publishedYear } }"}'
```

## Testing

```bash
uv run pytest app/tests/ --cov=app --cov-report=term-missing
```

Or via Docker:

```bash
docker-compose -f docker-compose.test.yml up --build --abort-on-container-exit
```

## Adding a new GraphQL field

1. Add/extend a `@strawberry.type` in [app/graphql/types.py](app/graphql/types.py).
2. Add storage logic in [app/graphql/store.py](app/graphql/store.py) (swap for a real DB-backed layer if this
   stops being a demo).
3. Add a `@strawberry.field` (query) or `@strawberry.mutation` in [app/graphql/schema.py](app/graphql/schema.py).
4. Add a test in [app/tests/test_graphql_endpoints.py](app/tests/test_graphql_endpoints.py).
