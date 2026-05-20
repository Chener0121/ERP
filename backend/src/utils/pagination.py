from math import ceil
from typing import Generic, TypeVar

from pydantic import BaseModel, computed_field
from sqlalchemy import func
from sqlalchemy.orm import Session

T = TypeVar("T")


class PaginationParams(BaseModel):
    page: int = 1
    page_size: int = 20


class PaginatedResponse(BaseModel, Generic[T]):
    items: list[T]
    total: int
    page: int
    page_size: int

    @computed_field
    @property
    def pages(self) -> int:
        return ceil(self.total / self.page_size) if self.page_size > 0 else 0


def apply_pagination(query, page: int, page_size: int, db: Session):
    total = db.query(func.count()).select_from(query.subquery()).scalar()
    items = query.offset((page - 1) * page_size).limit(page_size).all()
    return total, items
