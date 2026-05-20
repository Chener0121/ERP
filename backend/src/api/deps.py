from fastapi import Depends, Query, Request
from sqlalchemy.orm import Session

from src.database import get_db
from src.models.user import User
from src.utils.exceptions import ForbiddenException, UnauthorizedException
from src.utils.security import decode_token


def get_pagination_params(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
) -> dict:
    return {"page": page, "page_size": page_size}


def get_current_user(request: Request, db: Session = Depends(get_db)) -> User:
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        raise UnauthorizedException("未提供认证令牌")
    token = auth_header.split(" ", 1)[1]
    try:
        payload = decode_token(token)
        if payload.get("type") != "access":
            raise UnauthorizedException("无效的令牌类型")
        user_id = payload.get("sub")
        if user_id is None:
            raise UnauthorizedException("无效的令牌")
    except UnauthorizedException:
        raise
    except Exception:
        raise UnauthorizedException("无效的认证令牌")
    user = db.query(User).filter(User.id == int(user_id)).first()
    if user is None:
        raise UnauthorizedException("用户不存在")
    if not user.is_active:
        raise UnauthorizedException("用户已禁用")
    return user


def require_role(*roles: str):
    def checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in roles:
            raise ForbiddenException(f"需要角色: {', '.join(roles)}")
        return current_user

    return checker
