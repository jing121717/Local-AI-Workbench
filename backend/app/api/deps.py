from fastapi import Depends, Header, HTTPException
from sqlalchemy.orm import Session

from backend.app.core.limiter import limiter
from backend.app.core.security import decode_access_token
from backend.app.db.session import SessionLocal
from backend.app.repositories.user_repository import UserRepository


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
    authorization: str = Header(default=""),
    db: Session = Depends(get_db),
):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="缺少 Bearer 令牌")
    token = authorization.replace("Bearer ", "", 1)
    payload = decode_access_token(token)
    subject = payload.get("sub")
    if not subject:
        raise HTTPException(status_code=401, detail="令牌无效")
    user = UserRepository(db).get_by_id(int(subject))
    if not user:
        raise HTTPException(status_code=401, detail="用户不存在")
    return user


def rate_limit(user=Depends(get_current_user)):
    limiter.check(f"bucket:user:{user.id}")
    return True
