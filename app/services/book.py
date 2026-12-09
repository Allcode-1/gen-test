from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.infra.redis.cache import Cache, cache_key
from app.models.book import Book
from app.repositories.book import (
    BookRepository,
)
from app.schemas.book import (
    BookCreate,
    BookRead,
    BookUpdate,
)

CACHE_NAMESPACE = "book"


class BookService:
    def __init__(self, db: Session, cache: Cache):
        self.db = db
        self.cache = cache
        self.repository = BookRepository(db)

    def create(self, payload: BookCreate) -> Book:
        book = self.repository.create(
            title=payload.title,
            description=payload.description,
        )

        self.db.commit()
        self.db.refresh(book)

        return book

    def list(
        self,
        limit: int | None = None,
        offset: int = 0,
    ) -> list[Book]:
        return self.repository.list(limit, offset)

    def get(self, book_id: int) -> BookRead:
        key = cache_key(CACHE_NAMESPACE, book_id)
        cached = self.cache.get(key)
        if cached is not None:
            try:
                return BookRead.model_validate_json(cached)
            except ValidationError:
                # Schema changed since the entry was written: drop it, reload.
                self.cache.delete(key)

        book = self.repository.get_by_id(book_id)
        if book is None:
            raise AppError(404, "Book not found")

        result = BookRead.model_validate(book)
        self.cache.set(key, result.model_dump_json())
        return result

    def update(
        self,
        payload: BookUpdate,
        book_id: int,
    ) -> Book:
        book = self.repository.get_by_id(book_id)

        if book is None:
            raise AppError(404, "Book not found")

        updated_fields = payload.model_dump(exclude_unset=True)
        book = self.repository.update(
            book,
            updated_fields,
        )

        self.db.commit()
        self.cache.delete(cache_key(CACHE_NAMESPACE, book_id))
        self.db.refresh(book)

        return book

    def delete(self, book_id: int) -> None:
        book = self.repository.get_by_id(book_id)

        if book is None:
            raise AppError(404, "Book not found")

        self.repository.delete(book)
        self.db.commit()
        self.cache.delete(cache_key(CACHE_NAMESPACE, book_id))
