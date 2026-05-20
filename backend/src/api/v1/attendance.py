from datetime import date, datetime, time, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from src.api.deps import get_current_user, get_pagination_params, require_role
from src.database import get_db
from src.models.attendance import Attendance
from src.models.employee import Employee
from src.models.user import User
from src.schemas.attendance import AttendanceCheckIn, AttendanceCheckOut, AttendanceResponse, AttendanceStatistics
from src.utils.exceptions import BadRequestException, NotFoundException

router = APIRouter(prefix="/attendance", tags=["考勤管理"])

WORK_START = time(9, 0)
WORK_END = time(18, 0)


@router.post("/check-in")
def check_in(body: AttendanceCheckIn | None = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == current_user.employee_id).first() if current_user.employee_id else None
    if not emp:
        raise BadRequestException("未关联员工信息")
    today = date.today()
    existing = db.query(Attendance).filter(Attendance.employee_id == emp.id, Attendance.date == today).first()
    if existing and existing.check_in_time:
        raise BadRequestException("今日已签到")
    now = datetime.now()
    status = "normal" if now.time() <= WORK_START else "late"
    if existing:
        existing.check_in_time = now
        existing.status = status
        existing.remark = body.remark if body else None
        db.commit()
        return AttendanceResponse.model_validate(existing)
    record = Attendance(
        employee_id=emp.id, date=today, check_in_time=now, status=status,
        remark=body.remark if body else None,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return AttendanceResponse.model_validate(record)


@router.post("/check-out")
def check_out(body: AttendanceCheckOut | None = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == current_user.employee_id).first() if current_user.employee_id else None
    if not emp:
        raise BadRequestException("未关联员工信息")
    today = date.today()
    record = db.query(Attendance).filter(Attendance.employee_id == emp.id, Attendance.date == today).first()
    if not record or not record.check_in_time:
        raise BadRequestException("请先签到")
    if record.check_out_time:
        raise BadRequestException("今日已签退")
    now = datetime.now()
    record.check_out_time = now
    work_hours = round((now - record.check_in_time).seconds / 3600, 1)
    record.work_hours = work_hours
    if now.time() < WORK_END:
        record.status = "early"
    if body and body.remark:
        record.remark = (record.remark or "") + " | " + body.remark
    db.commit()
    return AttendanceResponse.model_validate(record)


@router.get("/today")
def get_today_attendance(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == current_user.employee_id).first() if current_user.employee_id else None
    if not emp:
        return {"checked_in": False, "checked_out": False}
    today = date.today()
    record = db.query(Attendance).filter(Attendance.employee_id == emp.id, Attendance.date == today).first()
    if not record:
        return {"checked_in": False, "checked_out": False}
    return {
        "checked_in": record.check_in_time is not None,
        "checked_out": record.check_out_time is not None,
        "check_in_time": record.check_in_time,
        "check_out_time": record.check_out_time,
        "status": record.status,
    }


@router.get("/records")
def list_attendance(
    pagination: dict = Depends(get_pagination_params),
    employee_id: int | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
    status: str | None = None,
    current_user=Depends(require_role("admin", "hr", "manager")),
    db: Session = Depends(get_db),
):
    query = db.query(Attendance)
    if employee_id:
        query = query.filter(Attendance.employee_id == employee_id)
    if start_date:
        query = query.filter(Attendance.date >= start_date)
    if end_date:
        query = query.filter(Attendance.date <= end_date)
    if status:
        query = query.filter(Attendance.status == status)
    total = query.count()
    records = query.order_by(Attendance.date.desc()).offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    items = []
    for r in records:
        data = AttendanceResponse.model_validate(r)
        if r.employee:
            data.employee_name = r.employee.name
        items.append(data.model_dump())
    return {"items": items, "total": total, "page": pagination["page"], "page_size": pagination["page_size"]}


@router.get("/my-records")
def my_attendance(
    pagination: dict = Depends(get_pagination_params),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not current_user.employee_id:
        return {"items": [], "total": 0, "page": pagination["page"], "page_size": pagination["page_size"]}
    query = db.query(Attendance).filter(Attendance.employee_id == current_user.employee_id)
    total = query.count()
    records = query.order_by(Attendance.date.desc()).offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    items = [AttendanceResponse.model_validate(r).model_dump() for r in records]
    return {"items": items, "total": total, "page": pagination["page"], "page_size": pagination["page_size"]}


@router.get("/statistics", response_model=AttendanceStatistics)
def attendance_statistics(
    year_month: str | None = None,
    current_user=Depends(require_role("admin", "hr")),
    db: Session = Depends(get_db),
):
    query = db.query(Attendance)
    if year_month:
        query = query.filter(Attendance.date.like(f"{year_month}%"))
    rows = query.all()
    stats = AttendanceStatistics()
    for r in rows:
        if r.status == "normal":
            stats.normal_count += 1
        elif r.status == "late":
            stats.late_count += 1
        elif r.status == "early":
            stats.early_count += 1
        elif r.status == "absent":
            stats.absent_count += 1
        elif r.status == "leave":
            stats.leave_count += 1
    return stats
