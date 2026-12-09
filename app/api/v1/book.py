from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.dependencies.pagination import Pagination, get_pagination
from app.infra.redis.cache import Cache, get_cache
from app.schemas.book import (
    BookCreate,
    BookRead,
    BookUpdate,
)
from app.services.book import BookService

router = APIRouter()
DbSession = Annotated[Session, Depends(get_db)]
PaginationDep = Annotated[Pagination, Depends(get_pagination)]
CacheDep = Annotated[Cache, Depends(get_cache)]


@router.post(
    "/",
    response_model=BookRead,
    status_code=status.HTTP_201_CREATED,
)
def add_book_router(
    payload: BookCreate,
    db: DbSession,
    cache: CacheDep,
):
    return BookService(db, cache).create(payload)


@router.get("/", response_model=list[BookRead])
def list_books_router(
    db: DbSession,
    pagination: PaginationDep,
    cache: CacheDep,
):
    return BookService(db, cache).list(pagination.limit, pagination.offset)


@router.get("/{book_id}", response_model=BookRead)
def get_book_router(
    book_id: int,
    db: DbSession,
    cache: CacheDep,
):
    return BookService(db, cache).get(book_id)


@router.patch("/{book_id}", response_model=BookRead)
def update_book_router(
    book_id: int,
    payload: BookUpdate,
    db: DbSession,
    cache: CacheDep,
):
    return BookService(db, cache).update(payload, book_id)


@router.delete(
    "/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_book_router(
    book_id: int,
    db: DbSession,
    cache: CacheDep,
):
    return BookService(db, cache).delete(book_id)
