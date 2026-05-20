from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.deps import get_current_user, get_pagination_params, require_role
from src.database import get_db
from src.models.user import User
from src.schemas.user import UserCreate, UserResponse, UserUpdate
from src.utils.exceptions import BadRequestException, NotFoundException
from src.utils.security import hash_password

router = APIRouter(prefix="/users", tags=["用户管理"])


@router.get("/", response_model=dict)
def list_users(
    pagination: dict = Depends(get_pagination_params),
    current_user: User = Depends(require_role("admin")),
    db: Session = Depends(get_db),
):
    query = db.query(User)
    total = query.count()
    users = query.offset((pagination["page"] - 1) * pagination["page_size"]).limit(pagination["page_size"]).all()
    return {
        "items": [UserResponse.model_validate(u).model_dump() for u in users],
        "total": total,
        "page": pagination["page"],
        "page_size": pagination["page_size"],
    }


@router.post("/", response_model=UserResponse)
def create_user(body: UserCreate, current_user: User = Depends(require_role("admin")), db: Session = Depends(get_db)):
    if db.query(User).filter(User.username == body.username).first():
        raise BadRequestException("用户名已存在")
    user = User(
        username=body.username,
        password_hash=hash_password(body.password),
        real_name=body.real_name,
        phone=body.phone,
        email=body.email,
        role=body.role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, current_user: User = Depends(require_role("admin")), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise NotFoundException("用户不存在")
    return user


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    body: UserUpdate,
    current_user: User = Depends(require_role("admin")),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise NotFoundException("用户不存在")
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(user, key, value)
    db.commit()
    db.refresh(user)
    return user


@router.delete("/{user_id}")
def delete_user(user_id: int, current_user: User = Depends(require_role("admin")), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise NotFoundException("用户不存在")
    user.is_active = False
    db.commit()
    return {"message": "用户已禁用"}
