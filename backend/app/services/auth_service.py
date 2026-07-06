from sqlalchemy.orm import Session

from backend.app.core.security import create_access_token, get_password_hash, verify_password
from backend.app.repositories.user_repository import UserRepository
from backend.app.schemas.auth import RegisterRequest, TokenResponse


class AuthService:
    def __init__(self, db: Session) -> None:
        self.users = UserRepository(db)

    def register(self, payload: RegisterRequest) -> TokenResponse:
        if self.users.get_by_username(payload.username):
            raise ValueError("用户名已存在")
        user = self.users.create(
            username=payload.username,
            nickname=payload.nickname,
            password_hash=get_password_hash(payload.password),
        )
        return TokenResponse(access_token=create_access_token(str(user.id)))

    def login(self, username: str, password: str) -> str | None:
        user = self.users.get_by_username(username)
        if not user or not verify_password(password, user.password_hash):
            return None
        return create_access_token(str(user.id))
