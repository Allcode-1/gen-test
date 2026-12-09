from fastapi import APIRouter

from app.auth.routes import router as auth_router
from app.api.v1 import book
from app.api.v1 import order
# pyarch:router-imports

v1_router = APIRouter(prefix="/api/v1")

v1_router.include_router(auth_router)
v1_router.include_router(
    book.router,
    prefix="/books",
    tags=["books"],
)
v1_router.include_router(
    order.router,
    prefix="/orders",
    tags=["orders"],
)
# pyarch:router-includes
