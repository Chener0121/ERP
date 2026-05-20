import os
import uuid

from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session

from src.api.deps import get_current_user, get_pagination_params, require_role
from src.config import settings
from src.database import get_db
from src.models.employee import Employee
from src.schemas.employee import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from src.utils.exceptions import BadRequestException, NotFoundException

router = APIRouter(prefix="/employees", tags=["员工管理"])


@router.get("/")
def list_employees(
    pagination: dict = Depends(get_pagination_params),
    name: str | None = None,
    emp_no: str | None = None,
    department_id: int | None = None,
    status: str | None = None,
    current_user=Depends(require_role("admin", "hr", "manager")),
    db: Session = Depends(get_db),
):
    query = db.query(Employee)
    if name:
        query = query.filter(Employee.name.like(f"%{name}%"))
    if emp_no:
        query = query.filter(Employee.emp_no.like(f"%{emp_no}%"))
    if department_id:
        query = query.filter(Employee.department_id == department_id)
    if status:
        query = query.filter(Employee.status == status)
    total = query.count()
    employees = query.order_by(Employee.created_at.desc()).offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    items = []
    for emp in employees:
        data = EmployeeResponse.model_validate(emp)
        if emp.department:
            data.department_name = emp.department.name
        if emp.position:
            data.position_name = emp.position.name
        items.append(data.model_dump())
    return {"items": items, "total": total, "page": pagination["page"], "page_size": pagination["page_size"]}


@router.post("/", response_model=EmployeeResponse)
def create_employee(body: EmployeeCreate, current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)):
    if db.query(Employee).filter(Employee.emp_no == body.emp_no).first():
        raise BadRequestException("工号已存在")
    emp = Employee(**body.model_dump())
    db.add(emp)
    db.commit()
    db.refresh(emp)
    return emp


@router.get("/{emp_id}", response_model=EmployeeResponse)
def get_employee(emp_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp:
        raise NotFoundException("员工不存在")
    data = EmployeeResponse.model_validate(emp)
    if emp.department:
        data.department_name = emp.department.name
    if emp.position:
        data.position_name = emp.position.name
    return data


@router.put("/{emp_id}", response_model=EmployeeResponse)
def update_employee(
    emp_id: int, body: EmployeeUpdate, current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)
):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp:
        raise NotFoundException("员工不存在")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(emp, key, value)
    db.commit()
    db.refresh(emp)
    return emp


@router.delete("/{emp_id}")
def delete_employee(emp_id: int, current_user=Depends(require_role("admin")), db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp:
        raise NotFoundException("员工不存在")
    emp.status = "resigned"
    db.commit()
    return {"message": "员工已离职处理"}


@router.post("/{emp_id}/avatar")
def upload_avatar(emp_id: int, file: UploadFile = File(...), current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp:
        raise NotFoundException("员工不存在")
    ext = os.path.splitext(file.filename)[1] if file.filename else ".jpg"
    filename = f"{uuid.uuid4().hex}{ext}"
    filepath = os.path.join(settings.UPLOAD_DIR, filename)
    with open(filepath, "wb") as f:
        content = file.file.read()
        f.write(content)
    emp.avatar = f"/uploads/{filename}"
    db.commit()
    return {"avatar": emp.avatar}
