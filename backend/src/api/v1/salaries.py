from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.deps import get_current_user, get_pagination_params, require_role
from src.database import get_db
from src.models.employee import Employee
from src.models.salary import Salary
from src.models.user import User
from src.schemas.salary import SalaryGenerate, SalaryResponse, SalaryUpdate
from src.utils.exceptions import BadRequestException, NotFoundException

router = APIRouter(prefix="/salaries", tags=["薪资管理"])


@router.get("/")
def list_salaries(
    pagination: dict = Depends(get_pagination_params),
    year_month: str | None = None,
    department_id: int | None = None,
    status: str | None = None,
    current_user=Depends(require_role("admin", "hr")),
    db: Session = Depends(get_db),
):
    query = db.query(Salary)
    if year_month:
        query = query.filter(Salary.year_month == year_month)
    if department_id:
        query = query.join(Employee).filter(Employee.department_id == department_id)
    if status:
        query = query.filter(Salary.status == status)
    total = query.count()
    salaries = query.order_by(Salary.year_month.desc()).offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    items = []
    for s in salaries:
        data = SalaryResponse.model_validate(s)
        if s.employee:
            data.employee_name = s.employee.name
        items.append(data.model_dump())
    return {"items": items, "total": total, "page": pagination["page"], "page_size": pagination["page_size"]}


@router.post("/generate")
def generate_salaries(body: SalaryGenerate, current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)):
    query = db.query(Employee).filter(Employee.status == "active")
    if body.department_id:
        query = query.filter(Employee.department_id == body.department_id)
    employees = query.all()
    if not employees:
        raise BadRequestException("没有符合条件的员工")
    created = 0
    for emp in employees:
        existing = db.query(Salary).filter(Salary.employee_id == emp.id, Salary.year_month == body.year_month).first()
        if existing:
            continue
        base = 8000.0
        allowance = 2000.0
        gross = base + allowance
        insurance = round(gross * 0.105, 2)
        taxable = gross - insurance - 5000
        tax = round(max(0, taxable * 0.1), 2) if taxable > 0 else 0
        salary = Salary(
            employee_id=emp.id,
            year_month=body.year_month,
            base_salary=base,
            position_allowance=allowance,
            gross_salary=gross,
            insurance=insurance,
            tax=tax,
            net_salary=round(gross - insurance - tax, 2),
        )
        db.add(salary)
        created += 1
    db.commit()
    return {"message": f"成功生成 {created} 条薪资记录"}


@router.get("/my")
def my_salaries(
    pagination: dict = Depends(get_pagination_params),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not current_user.employee_id:
        return {"items": [], "total": 0, "page": pagination["page"], "page_size": pagination["page_size"]}
    query = db.query(Salary).filter(Salary.employee_id == current_user.employee_id)
    total = query.count()
    salaries = query.order_by(Salary.year_month.desc()).offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    items = [SalaryResponse.model_validate(s).model_dump() for s in salaries]
    return {"items": items, "total": total, "page": pagination["page"], "page_size": pagination["page_size"]}


@router.get("/{salary_id}", response_model=SalaryResponse)
def get_salary(salary_id: int, current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)):
    salary = db.query(Salary).filter(Salary.id == salary_id).first()
    if not salary:
        raise NotFoundException("薪资记录不存在")
    data = SalaryResponse.model_validate(salary)
    if salary.employee:
        data.employee_name = salary.employee.name
    return data


@router.put("/{salary_id}", response_model=SalaryResponse)
def update_salary(salary_id: int, body: SalaryUpdate, current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)):
    salary = db.query(Salary).filter(Salary.id == salary_id).first()
    if not salary:
        raise NotFoundException("薪资记录不存在")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(salary, key, value)
    salary.gross_salary = (
        salary.base_salary + salary.position_allowance + salary.meal_allowance
        + salary.transport_allowance + salary.overtime_pay + salary.bonus
    )
    salary.net_salary = round(
        salary.gross_salary - salary.absence_deduction - salary.insurance - salary.tax, 2
    )
    db.commit()
    db.refresh(salary)
    return salary


@router.put("/{salary_id}/confirm")
def confirm_salary(salary_id: int, current_user=Depends(require_role("admin")), db: Session = Depends(get_db)):
    salary = db.query(Salary).filter(Salary.id == salary_id).first()
    if not salary:
        raise NotFoundException("薪资记录不存在")
    salary.status = "confirmed"
    db.commit()
    return {"message": "薪资已确认"}
