# backend/app/db/init_db.py

from app.db.base import Base
from app.db.session import engine

# models/__init__.py 에서 이미 모든 모델을 import하고 있으므로
# 여기서 중복 import하지 않고 __init__.py 를 통해 등록합니다
import app.models  # noqa: F401


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
    print("Database initialized. Tables:")
    for table_name in Base.metadata.tables.keys():
        print(f"  - {table_name}")


if __name__ == "__main__":
    init_db()