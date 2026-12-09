from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.models.order import Order
from app.repositories.order import (
    OrderRepository,
)
from app.schemas.order import (
    OrderCreate,
    OrderUpdate,
)


class OrderService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = OrderRepository(db)

    def create(self, payload: OrderCreate) -> Order:
        order = self.repository.create(
            title=payload.title,
            description=payload.description,
        )

        self.db.commit()
        self.db.refresh(order)

        return order

    def list(
        self,
        limit: int | None = None,
        offset: int = 0,
    ) -> list[Order]:
        return self.repository.list(limit, offset)

    def get(self, order_id: int) -> Order:
        order = self.repository.get_by_id(order_id)

        if order is None:
            raise AppError(404, "Order not found")

        return order

    def update(
        self,
        payload: OrderUpdate,
        order_id: int,
    ) -> Order:
        order = self.repository.get_by_id(order_id)

        if order is None:
            raise AppError(404, "Order not found")

        updated_fields = payload.model_dump(exclude_unset=True)
        order = self.repository.update(
            order,
            updated_fields,
        )

        self.db.commit()
        self.db.refresh(order)

        return order

    def delete(self, order_id: int) -> None:
        order = self.repository.get_by_id(order_id)

        if order is None:
            raise AppError(404, "Order not found")

        self.repository.delete(order)
        self.db.commit()
