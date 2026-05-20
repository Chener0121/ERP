from datetime import date

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from src.api.deps import get_current_user
from src.database import get_db
from src.models.attendance import Attendance
from src.models.department import Department
from src.models.employee import Employee
from src.models.leave import Leave
from src.models.user import User

router = APIRouter(prefix="/dashboard", tags=["仪表盘"])


@router.get("/stats")
def get_stats(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    total = db.query(Employee).count()
    active = db.query(Employee).filter(Employee.status == "active").count()
    today = date.today()
    month_start = date(today.year, today.month, 1)
    new_hires = db.query(Employee).filter(Employee.hire_date >= month_start).count()
    resigned = db.query(Employee).filter(Employee.status == "resigned").count()
    pending_leaves = db.query(Leave).filter(Leave.status == "pending").count()
    return {
        "total_employees": total,
        "active_employees": active,
        "new_hires_this_month": new_hires,
        "resigned_employees": resigned,
        "pending_leaves": pending_leaves,
    }


@router.get("/department-distribution")
def department_distribution(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    results = (
        db.query(Department.name, func.count(Employee.id).label("count"))
        .join(Employee, Employee.department_id == Department.id, isouter=True)
        .group_by(Department.id)
        .all()
    )
    return [{"name": r.name, "value": r.count} for r in results]


@router.get("/attendance-summary")
def attendance_summary(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    today = date.today()
    results = (
        db.query(Attendance.status, func.count(Attendance.id).label("count"))
        .filter(Attendance.date >= today.replace(day=1))
        .group_by(Attendance.status)
        .all()
    )
    return {r.status: r.count for r in results}


@router.get("/recent-activities")
def recent_activities(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    recent_employees = db.query(Employee).order_by(Employee.created_at.desc()).limit(5).all()
    recent_leaves = db.query(Leave).order_by(Leave.created_at.desc()).limit(5).all()
    return {
        "recent_employees": [
            {"id": e.id, "name": e.name, "emp_no": e.emp_no, "hire_date": str(e.hire_date)}
            for e in recent_employees
        ],
        "recent_leaves": [
            {"id": l.id, "employee_name": l.employee.name if l.employee else "", "leave_type": l.leave_type, "status": l.status}
            for l in recent_leaves
        ],
    }
