from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.deps import get_current_user, get_pagination_params, require_role
from src.database import get_db
from src.models.department import Department
from src.models.employee import Employee
from src.schemas.department import DepartmentCreate, DepartmentResponse, DepartmentUpdate
from src.utils.exceptions import BadRequestException, NotFoundException

router = APIRouter(prefix="/departments", tags=["部门管理"])


def build_tree(departments: list, parent_id: int | None = None) -> list:
    tree = []
    for dept in departments:
        if dept.parent_id == parent_id:
            children = build_tree(departments, dept.id)
            item = DepartmentResponse.model_validate(dept)
            item.children = children if children else None
            tree.append(item)
    return tree


@router.get("/tree")
def get_department_tree(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    departments = db.query(Department).filter(Department.status == 1).order_by(Department.sort_order).all()
    tree = build_tree(departments)
    return tree


@router.get("/flat")
def get_department_flat(
    pagination: dict = Depends(get_pagination_params),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    query = db.query(Department)
    total = query.count()
    departments = query.order_by(Department.sort_order).offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    return {
        "items": [DepartmentResponse.model_validate(d).model_dump() for d in departments],
        "total": total,
        "page": pagination["page"],
        "page_size": pagination["page_size"],
    }


@router.post("/", response_model=DepartmentResponse)
def create_department(body: DepartmentCreate, current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)):
    dept = Department(**body.model_dump())
    db.add(dept)
    db.commit()
    db.refresh(dept)
    return dept


@router.put("/{dept_id}", response_model=DepartmentResponse)
def update_department(dept_id: int, body: DepartmentUpdate, current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)):
    dept = db.query(Department).filter(Department.id == dept_id).first()
    if not dept:
        raise NotFoundException("部门不存在")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(dept, key, value)
    db.commit()
    db.refresh(dept)
    return dept


@router.delete("/{dept_id}")
def delete_department(dept_id: int, current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)):
    dept = db.query(Department).filter(Department.id == dept_id).first()
    if not dept:
        raise NotFoundException("部门不存在")
    if db.query(Department).filter(Department.parent_id == dept_id).count() > 0:
        raise BadRequestException("该部门下有子部门，无法删除")
    if db.query(Employee).filter(Employee.department_id == dept_id).count() > 0:
        raise BadRequestException("该部门下有员工，无法删除")
    db.delete(dept)
    db.commit()
    return {"message": "删除成功"}
