from datetime import datetime

from pydantic import BaseModel


class SalaryGenerate(BaseModel):
    year_month: str
    department_id: int | None = None


class SalaryUpdate(BaseModel):
    base_salary: float | None = None
    position_allowance: float | None = None
    meal_allowance: float | None = None
    transport_allowance: float | None = None
    overtime_pay: float | None = None
    bonus: float | None = None
    absence_deduction: float | None = None
    insurance: float | None = None
    tax: float | None = None


class SalaryResponse(BaseModel):
    id: int
    employee_id: int
    employee_name: str | None = None
    year_month: str
    base_salary: float
    position_allowance: float
    meal_allowance: float
    transport_allowance: float
    overtime_pay: float
    bonus: float
    absence_deduction: float
    insurance: float
    tax: float
    gross_salary: float
    net_salary: float
    status: str
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = {"from_attributes": True}
