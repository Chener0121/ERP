from datetime import datetime

from pydantic import BaseModel


class DepartmentBase(BaseModel):
    name: str
    parent_id: int | None = None
    leader: str | None = None
    phone: str | None = None
    sort_order: int = 0
    status: int = 1


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentUpdate(BaseModel):
    name: str | None = None
    parent_id: int | None = None
    leader: str | None = None
    phone: str | None = None
    sort_order: int | None = None
    status: int | None = None


class DepartmentResponse(DepartmentBase):
    id: int
    created_at: datetime | None = None
    children: list["DepartmentResponse"] | None = None
    employee_count: int | None = None

    model_config = {"from_attributes": True}
