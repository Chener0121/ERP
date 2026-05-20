from datetime import datetime

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.deps import get_current_user, get_pagination_params, require_role
from src.database import get_db
from src.models.employee import Employee
from src.models.leave import Leave
from src.models.user import User
from src.schemas.leave import LeaveApprove, LeaveCreate, LeaveResponse
from src.utils.exceptions import BadRequestException, NotFoundException

router = APIRouter(prefix="/leaves", tags=["请假管理"])


@router.get("/")
def list_leaves(
    pagination: dict = Depends(get_pagination_params),
    employee_id: int | None = None,
    status: str | None = None,
    leave_type: str | None = None,
    current_user=Depends(require_role("admin", "hr", "manager")),
    db: Session = Depends(get_db),
):
    query = db.query(Leave)
    if employee_id:
        query = query.filter(Leave.employee_id == employee_id)
    if status:
        query = query.filter(Leave.status == status)
    if leave_type:
        query = query.filter(Leave.leave_type == leave_type)
    total = query.count()
    leaves = query.order_by(Leave.created_at.desc()).offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    items = []
    for lv in leaves:
        data = LeaveResponse.model_validate(lv)
        if lv.employee:
            data.employee_name = lv.employee.name
        if lv.approver:
            data.approver_name = lv.approver.real_name or lv.approver.username
        items.append(data.model_dump())
    return {"items": items, "total": total, "page": pagination["page"], "page_size": pagination["page_size"]}


@router.post("/", response_model=LeaveResponse)
def create_leave(body: LeaveCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not current_user.employee_id:
        raise BadRequestException("未关联员工信息")
    leave = Leave(employee_id=current_user.employee_id, **body.model_dump())
    db.add(leave)
    db.commit()
    db.refresh(leave)
    data = LeaveResponse.model_validate(leave)
    data.employee_name = current_user.real_name or current_user.username
    return data


@router.get("/my")
def my_leaves(
    pagination: dict = Depends(get_pagination_params),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not current_user.employee_id:
        return {"items": [], "total": 0, "page": pagination["page"], "page_size": pagination["page_size"]}
    query = db.query(Leave).filter(Leave.employee_id == current_user.employee_id)
    total = query.count()
    leaves = query.order_by(Leave.created_at.desc()).offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    items = [LeaveResponse.model_validate(lv).model_dump() for lv in leaves]
    return {"items": items, "total": total, "page": pagination["page"], "page_size": pagination["page_size"]}


@router.put("/{leave_id}/approve")
def approve_leave(
    leave_id: int, body: LeaveApprove | None = None,
    current_user: User = Depends(require_role("admin", "hr", "manager")),
    db: Session = Depends(get_db),
):
    leave = db.query(Leave).filter(Leave.id == leave_id).first()
    if not leave:
        raise NotFoundException("请假记录不存在")
    if leave.status != "pending":
        raise BadRequestException("该请假申请已处理")
    leave.status = "approved"
    leave.approver_id = current_user.id
    leave.approve_time = datetime.now()
    if body and body.remark:
        leave.approve_remark = body.remark
    db.commit()
    return {"message": "审批通过"}


@router.put("/{leave_id}/reject")
def reject_leave(
    leave_id: int, body: LeaveApprove | None = None,
    current_user: User = Depends(require_role("admin", "hr", "manager")),
    db: Session = Depends(get_db),
):
    leave = db.query(Leave).filter(Leave.id == leave_id).first()
    if not leave:
        raise NotFoundException("请假记录不存在")
    if leave.status != "pending":
        raise BadRequestException("该请假申请已处理")
    leave.status = "rejected"
    leave.approver_id = current_user.id
    leave.approve_time = datetime.now()
    if body:
        leave.approve_remark = body.remark
    db.commit()
    return {"message": "已驳回"}
