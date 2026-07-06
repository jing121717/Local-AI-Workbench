from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.api.deps import get_current_user, get_db
from backend.app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserInfo
from backend.app.services.auth_service import AuthService


router = APIRouter()


@router.post("/register", response_model=TokenResponse)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.register(payload)


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    token = service.login(payload.username, payload.password)
    if not token:
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    return TokenResponse(access_token=token)


@router.get("/me", response_model=UserInfo)
def me(user=Depends(get_current_user)):
    return UserInfo(id=user.id, username=user.username, nickname=user.nickname)
