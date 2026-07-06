"""初始化数据库表并创建默认管理员账号。"""

import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from backend.app.core.config import settings
from backend.app.core.security import get_password_hash
from backend.app.db.base import Base
from backend.app.db.session import SessionLocal, engine
from backend.app.models.user import User


def main() -> None:
    Base.metadata.create_all(bind=engine)
    session = SessionLocal()
    try:
        admin = session.query(User).filter(User.username == "admin").first()
        if not admin:
            admin = User(
                username="admin",
                nickname="本地管理员",
                password_hash=get_password_hash("Admin@123456"),
            )
            session.add(admin)
            session.commit()
            print("默认管理员已创建：admin / Admin@123456")
        else:
            print("数据库已初始化，管理员已存在。")
        print(f"数据库连接：{settings.database_url}")
    finally:
        session.close()


if __name__ == "__main__":
    main()
