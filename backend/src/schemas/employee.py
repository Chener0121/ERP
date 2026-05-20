from datetime import date, datetime

from pydantic import BaseModel


class EmployeeBase(BaseModel):
    emp_no: str
    name: str
    gender: str | None = None
    birth_date: date | None = None
    id_card: str | None = None
    phone: str | None = None
    email: str | None = None
    address: str | None = None
    department_id: int | None = None
    position_id: int | None = None
    hire_date: date
    status: str = "active"
    education: str | None = None
    emergency_contact: str | None = None
    emergency_phone: str | None = None
    remark: str | None = None


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(BaseModel):
    emp_no: str | None = None
    name: str | None = None
    gender: str | None = None
    birth_date: date | None = None
    id_card: str | None = None
    phone: str | None = None
    email: str | None = None
    address: str | None = None
    department_id: int | None = None
    position_id: int | None = None
    hire_date: date | None = None
    leave_date: date | None = None
    status: str | None = None
    education: str | None = None
    emergency_contact: str | None = None
    emergency_phone: str | None = None
    remark: str | None = None


class EmployeeResponse(EmployeeBase):
    id: int
    avatar: str | None = None
    leave_date: date | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
    department_name: str | None = None
    position_name: str | None = None

    model_config = {"from_attributes": True}
