from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.deps import get_current_user, get_pagination_params, require_role
from src.database import get_db
from src.models.department import Department
from src.models.employee import Employee
from src.models.position import Position
from src.schemas.position import PositionCreate, PositionResponse, PositionUpdate
from src.utils.exceptions import BadRequestException, NotFoundException

router = APIRouter(prefix="/positions", tags=["岗位管理"])


@router.get("/")
def list_positions(
    pagination: dict = Depends(get_pagination_params),
    department_id: int | None = None,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    query = db.query(Position)
    if department_id:
        query = query.filter(Position.department_id == department_id)
    total = query.count()
    positions = query.offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    items = []
    for p in positions:
        data = PositionResponse.model_validate(p)
        if p.department:
            data.department_name = p.department.name
        data.employee_count = db.query(Employee).filter(Employee.position_id == p.id).count()
        items.append(data.model_dump())
    return {"items": items, "total": total, "page": pagination["page"], "page_size": pagination["page_size"]}


@router.post("/", response_model=PositionResponse)
def create_position(body: PositionCreate, current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)):
    if body.code and db.query(Position).filter(Position.code == body.code).first():
        raise BadRequestException("岗位编码已存在")
    position = Position(**body.model_dump())
    db.add(position)
    db.commit()
    db.refresh(position)
    return position


@router.put("/{position_id}", response_model=PositionResponse)
def update_position(
    position_id: int, body: PositionUpdate, current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)
):
    position = db.query(Position).filter(Position.id == position_id).first()
    if not position:
        raise NotFoundException("岗位不存在")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(position, key, value)
    db.commit()
    db.refresh(position)
    return position


@router.delete("/{position_id}")
def delete_position(position_id: int, current_user=Depends(require_role("admin", "hr")), db: Session = Depends(get_db)):
    position = db.query(Position).filter(Position.id == position_id).first()
    if not position:
        raise NotFoundException("岗位不存在")
    if db.query(Employee).filter(Employee.position_id == position_id).count() > 0:
        raise BadRequestException("该岗位下有员工，无法删除")
    db.delete(position)
    db.commit()
    return {"message": "删除成功"}
