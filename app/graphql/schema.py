import strawberry

from app.graphql import store
from app.graphql.types import Book, BookInput


@strawberry.type
class Query:
    @strawberry.field(description="List all books in the library.")
    def books(self) -> list[Book]:
        return store.list_books()

    @strawberry.field(description="Look up a single book by id.")
    def book(self, id: int) -> Book | None:  # noqa: A002 - GraphQL field name
        return store.get_book(id)


@strawberry.type
class Mutation:
    @strawberry.mutation(description="Add a new book to the library.")
    def add_book(self, book: BookInput) -> Book:
        return store.add_book(book.title, book.author, book.published_year)

    @strawberry.mutation(description="Remove a book from the library by id.")
    def delete_book(self, id: int) -> bool:  # noqa: A002 - GraphQL field name
        return store.delete_book(id)


schema = strawberry.Schema(query=Query, mutation=Mutation)
