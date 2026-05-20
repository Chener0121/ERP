from datetime import datetime

from pydantic import BaseModel


class PerformanceBase(BaseModel):
    employee_id: int
    period: str
    work_score: int | None = None
    attitude_score: int | None = None
    ability_score: int | None = None
    teamwork_score: int | None = None
    comment: str | None = None


class PerformanceCreate(PerformanceBase):
    pass


class PerformanceUpdate(BaseModel):
    work_score: int | None = None
    attitude_score: int | None = None
    ability_score: int | None = None
    teamwork_score: int | None = None
    comment: str | None = None
    status: str | None = None


class PerformanceResponse(BaseModel):
    id: int
    employee_id: int
    employee_name: str | None = None
    reviewer_id: int
    reviewer_name: str | None = None
    period: str
    work_score: int | None = None
    attitude_score: int | None = None
    ability_score: int | None = None
    teamwork_score: int | None = None
    total_score: float | None = None
    level: str | None = None
    comment: str | None = None
    status: str
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = {"from_attributes": True}
