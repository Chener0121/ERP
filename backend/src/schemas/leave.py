from datetime import date, datetime

from pydantic import BaseModel


class LeaveBase(BaseModel):
    leave_type: str
    start_date: date
    end_date: date
    days: float
    reason: str | None = None


class LeaveCreate(LeaveBase):
    pass


class LeaveApprove(BaseModel):
    remark: str | None = None


class LeaveResponse(LeaveBase):
    id: int
    employee_id: int
    employee_name: str | None = None
    status: str
    approver_id: int | None = None
    approver_name: str | None = None
    approve_time: datetime | None = None
    approve_remark: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = {"from_attributes": True}
