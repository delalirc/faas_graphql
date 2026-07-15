import strawberry


@strawberry.type
class Book:
    id: int
    title: str
    author: str
    published_year: int


@strawberry.input
class BookInput:
    title: str
    author: str
    published_year: int
