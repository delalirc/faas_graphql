"""In-memory data store for the books GraphQL example (no database in this service)."""

from app.graphql.types import Book

_books: list[Book] = [
    Book(id=1, title="Dune", author="Frank Herbert", published_year=1965),
    Book(id=2, title="Neuromancer", author="William Gibson", published_year=1984),
    Book(id=3, title="Foundation", author="Isaac Asimov", published_year=1951),
]
_next_id = len(_books) + 1


def list_books() -> list[Book]:
    return list(_books)


def get_book(book_id: int) -> Book | None:
    return next((book for book in _books if book.id == book_id), None)


def add_book(title: str, author: str, published_year: int) -> Book:
    global _next_id
    book = Book(id=_next_id, title=title, author=author, published_year=published_year)
    _books.append(book)
    _next_id += 1
    return book


def delete_book(book_id: int) -> bool:
    book = get_book(book_id)
    if book is None:
        return False
    _books.remove(book)
    return True
