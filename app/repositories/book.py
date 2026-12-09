from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.book import Book


def _apply_pagination(statement, limit: int | None, offset: int):
    if offset:
        statement = statement.offset(offset)
    if limit is not None:
        statement = statement.limit(limit)
    return statement


class BookRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        title: str,
        description: str | None,
    ) -> Book:
        book = Book(
            title=title,
            description=description,
        )

        self.db.add(book)
        return book

    def get_by_id(
        self,
        book_id: int,
    ) -> Book | None:
        statement = select(Book).where(
            Book.id == book_id,
        )
        return self.db.scalar(statement)

    def list(
        self,
        limit: int | None = None,
        offset: int = 0,
    ) -> list[Book]:
        statement = select(Book).order_by(Book.id)

        resources = _apply_pagination(statement, limit, offset)
        return list(self.db.scalars(resources).all())

    def update(
        self,
        book: Book,
        values: dict[str, object],
    ) -> Book:

        for field, value in values.items():
            setattr(book, field, value)

        return book

    def delete(self, book: Book) -> None:
        self.db.delete(book)
