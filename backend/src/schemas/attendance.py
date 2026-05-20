from datetime import date, datetime

from pydantic import BaseModel


class AttendanceCheckIn(BaseModel):
    remark: str | None = None


class AttendanceCheckOut(BaseModel):
    remark: str | None = None


class AttendanceResponse(BaseModel):
    id: int
    employee_id: int
    employee_name: str | None = None
    date: date
    check_in_time: datetime | None = None
    check_out_time: datetime | None = None
    status: str
    work_hours: float | None = None
    remark: str | None = None
    created_at: datetime | None = None

    model_config = {"from_attributes": True}


class AttendanceStatistics(BaseModel):
    normal_count: int = 0
    late_count: int = 0
    early_count: int = 0
    absent_count: int = 0
    leave_count: int = 0
