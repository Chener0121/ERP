from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.deps import get_current_user, get_pagination_params, require_role
from src.database import get_db
from src.models.employee import Employee
from src.models.performance import Performance
from src.models.user import User
from src.schemas.performance import PerformanceCreate, PerformanceResponse, PerformanceUpdate
from src.utils.exceptions import NotFoundException

router = APIRouter(prefix="/performance", tags=["绩效管理"])


def calc_level(score: float) -> str:
    if score >= 90:
        return "S"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    return "D"


@router.get("/")
def list_performances(
    pagination: dict = Depends(get_pagination_params),
    employee_id: int | None = None,
    period: str | None = None,
    current_user=Depends(require_role("admin", "hr", "manager")),
    db: Session = Depends(get_db),
):
    query = db.query(Performance)
    if employee_id:
        query = query.filter(Performance.employee_id == employee_id)
    if period:
        query = query.filter(Performance.period == period)
    total = query.count()
    records = query.order_by(Performance.created_at.desc()).offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    items = []
    for p in records:
        data = PerformanceResponse.model_validate(p)
        if p.employee:
            data.employee_name = p.employee.name
        if p.reviewer:
            data.reviewer_name = p.reviewer.real_name or p.reviewer.username
        items.append(data.model_dump())
    return {"items": items, "total": total, "page": pagination["page"], "page_size": pagination["page_size"]}


@router.post("/", response_model=PerformanceResponse)
def create_performance(
    body: PerformanceCreate, current_user: User = Depends(require_role("admin", "hr", "manager")), db: Session = Depends(get_db)
):
    scores = [s for s in [body.work_score, body.attitude_score, body.ability_score, body.teamwork_score] if s is not None]
    total_score = round(sum(scores) / len(scores), 1) if scores else None
    level = calc_level(total_score) if total_score is not None else None
    record = Performance(
        **body.model_dump(),
        reviewer_id=current_user.id,
        total_score=total_score,
        level=level,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    data = PerformanceResponse.model_validate(record)
    if record.employee:
        data.employee_name = record.employee.name
    data.reviewer_name = current_user.real_name or current_user.username
    return data


@router.get("/my")
def my_performances(
    pagination: dict = Depends(get_pagination_params),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not current_user.employee_id:
        return {"items": [], "total": 0, "page": pagination["page"], "page_size": pagination["page_size"]}
    query = db.query(Performance).filter(Performance.employee_id == current_user.employee_id)
    total = query.count()
    records = query.order_by(Performance.created_at.desc()).offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    items = []
    for p in records:
        data = PerformanceResponse.model_validate(p)
        if p.employee:
            data.employee_name = p.employee.name
        if p.reviewer:
            data.reviewer_name = p.reviewer.real_name or p.reviewer.username
        items.append(data.model_dump())
    return {"items": items, "total": total, "page": pagination["page"], "page_size": pagination["page_size"]}


@router.get("/{perf_id}", response_model=PerformanceResponse)
def get_performance(perf_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    record = db.query(Performance).filter(Performance.id == perf_id).first()
    if not record:
        raise NotFoundException("绩效记录不存在")
    data = PerformanceResponse.model_validate(record)
    if record.employee:
        data.employee_name = record.employee.name
    if record.reviewer:
        data.reviewer_name = record.reviewer.real_name or record.reviewer.username
    return data


@router.put("/{perf_id}", response_model=PerformanceResponse)
def update_performance(
    perf_id: int, body: PerformanceUpdate, current_user=Depends(require_role("admin", "hr", "manager")), db: Session = Depends(get_db)
):
    record = db.query(Performance).filter(Performance.id == perf_id).first()
    if not record:
        raise NotFoundException("绩效记录不存在")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(record, key, value)
    scores = [s for s in [record.work_score, record.attitude_score, record.ability_score, record.teamwork_score] if s is not None]
    if scores:
        record.total_score = round(sum(scores) / len(scores), 1)
        record.level = calc_level(record.total_score)
    db.commit()
    db.refresh(record)
    data = PerformanceResponse.model_validate(record)
    if record.employee:
        data.employee_name = record.employee.name
    if record.reviewer:
        data.reviewer_name = record.reviewer.real_name or record.reviewer.username
    return data
