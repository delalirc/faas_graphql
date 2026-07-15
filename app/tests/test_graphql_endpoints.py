"""Tests for the GraphQL endpoint (books example)."""

from fastapi.testclient import TestClient

GRAPHQL_URL = "/faas-graphql/graphql"


class TestGraphQLEndpoint:
    """Queries and mutations against the in-memory books schema."""

    def test_query_books(self, client: TestClient) -> None:
        query = "{ books { id title author publishedYear } }"
        r = client.post(GRAPHQL_URL, json={"query": query})
        assert r.status_code == 200
        data = r.json()
        assert "errors" not in data
        assert len(data["data"]["books"]) >= 1

    def test_query_single_book(self, client: TestClient) -> None:
        query = "{ book(id: 1) { title author } }"
        r = client.post(GRAPHQL_URL, json={"query": query})
        assert r.status_code == 200
        data = r.json()
        assert data["data"]["book"]["title"]

    def test_query_missing_book_returns_null(self, client: TestClient) -> None:
        query = "{ book(id: 9999) { title } }"
        r = client.post(GRAPHQL_URL, json={"query": query})
        assert r.status_code == 200
        data = r.json()
        assert data["data"]["book"] is None

    def test_add_book_mutation(self, client: TestClient) -> None:
        mutation = """
        mutation {
          addBook(book: {title: "Test Book", author: "Test Author", publishedYear: 2024}) {
            id
            title
          }
        }
        """
        r = client.post(GRAPHQL_URL, json={"query": mutation})
        assert r.status_code == 200
        data = r.json()
        assert data["data"]["addBook"]["title"] == "Test Book"

    def test_delete_book_mutation(self, client: TestClient) -> None:
        mutation = "mutation { deleteBook(id: 2) }"
        r = client.post(GRAPHQL_URL, json={"query": mutation})
        assert r.status_code == 200
        data = r.json()
        assert data["data"]["deleteBook"] is True
