from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_active_user
from app.db.session import get_db
from app.dependencies.pagination import Pagination, get_pagination
from app.models.user import User
from app.schemas.order import (
    OrderCreate,
    OrderRead,
    OrderUpdate,
)
from app.services.order import OrderService

router = APIRouter()
DbSession = Annotated[Session, Depends(get_db)]
CurrentUser = Annotated[User, Depends(get_current_active_user)]
PaginationDep = Annotated[Pagination, Depends(get_pagination)]


@router.post(
    "/",
    response_model=OrderRead,
    status_code=status.HTTP_201_CREATED,
)
def add_order_router(
    payload: OrderCreate,
    user: CurrentUser,
    db: DbSession,
):
    return OrderService(db).create(payload)


@router.get("/", response_model=list[OrderRead])
def list_orders_router(
    user: CurrentUser,
    db: DbSession,
    pagination: PaginationDep,
):
    return OrderService(db).list(pagination.limit, pagination.offset)


@router.get("/{order_id}", response_model=OrderRead)
def get_order_router(
    order_id: int,
    user: CurrentUser,
    db: DbSession,
):
    return OrderService(db).get(order_id)


@router.patch("/{order_id}", response_model=OrderRead)
def update_order_router(
    order_id: int,
    payload: OrderUpdate,
    user: CurrentUser,
    db: DbSession,
):
    return OrderService(db).update(payload, order_id)


@router.delete(
    "/{order_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_order_router(
    order_id: int,
    user: CurrentUser,
    db: DbSession,
):
    return OrderService(db).delete(order_id)
