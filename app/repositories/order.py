from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.order import Order


def _apply_pagination(statement, limit: int | None, offset: int):
    if offset:
        statement = statement.offset(offset)
    if limit is not None:
        statement = statement.limit(limit)
    return statement


class OrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        title: str,
        description: str | None,
    ) -> Order:
        order = Order(
            title=title,
            description=description,
        )

        self.db.add(order)
        return order

    def get_by_id(
        self,
        order_id: int,
    ) -> Order | None:
        statement = select(Order).where(
            Order.id == order_id,
        )
        return self.db.scalar(statement)

    def list(
        self,
        limit: int | None = None,
        offset: int = 0,
    ) -> list[Order]:
        statement = select(Order).order_by(Order.id)

        resources = _apply_pagination(statement, limit, offset)
        return list(self.db.scalars(resources).all())

    def update(
        self,
        order: Order,
        values: dict[str, object],
    ) -> Order:

        for field, value in values.items():
            setattr(order, field, value)

        return order

    def delete(self, order: Order) -> None:
        self.db.delete(order)
