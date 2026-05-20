from datetime import datetime

from pydantic import BaseModel


class PositionBase(BaseModel):
    name: str
    code: str | None = None
    department_id: int | None = None
    level: int = 1
    description: str | None = None
    status: int = 1


class PositionCreate(PositionBase):
    pass


class PositionUpdate(BaseModel):
    name: str | None = None
    code: str | None = None
    department_id: int | None = None
    level: int | None = None
    description: str | None = None
    status: int | None = None


class PositionResponse(PositionBase):
    id: int
    created_at: datetime | None = None
    department_name: str | None = None
    employee_count: int | None = None

    model_config = {"from_attributes": True}
