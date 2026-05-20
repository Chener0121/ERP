from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.deps import get_current_user
from src.database import get_db
from src.models.user import User
from src.schemas.auth import ChangePasswordRequest, LoginRequest, RefreshRequest, TokenResponse
from src.schemas.user import UserInfo
from src.services.auth import AuthService
from src.utils.exceptions import BadRequestException, UnauthorizedException
from src.utils.security import decode_token

router = APIRouter(prefix="/auth", tags=["认证"])


@router.post("/login", response_model=TokenResponse)
def login(body: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == body.username).first()
    if not user or not user.is_active:
        raise UnauthorizedException("用户名或密码错误")
    from src.utils.security import verify_password

    if not verify_password(body.password, user.password_hash):
        raise UnauthorizedException("用户名或密码错误")
    return AuthService.create_tokens(user)


@router.post("/refresh", response_model=TokenResponse)
def refresh_token(body: RefreshRequest, db: Session = Depends(get_db)):
    try:
        payload = decode_token(body.refresh_token)
        if payload.get("type") != "refresh":
            raise UnauthorizedException("无效的刷新令牌")
        user_id = payload.get("sub")
    except UnauthorizedException:
        raise
    except Exception:
        raise UnauthorizedException("无效的刷新令牌")
    user = db.query(User).filter(User.id == int(user_id)).first()
    if not user or not user.is_active:
        raise UnauthorizedException("用户不存在")
    return AuthService.create_tokens(user)


@router.get("/me", response_model=UserInfo)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user


@router.put("/me/password")
def change_password(
    body: ChangePasswordRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    from src.utils.security import verify_password, hash_password

    if not verify_password(body.old_password, current_user.password_hash):
        raise BadRequestException("原密码错误")
    current_user.password_hash = hash_password(body.new_password)
    db.commit()
    return {"message": "密码修改成功"}
