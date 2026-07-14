from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker, Session

from app.core.config import settings

# SQLite 사용을 위한 Engine 생성
# check_same_thread=False : FastAPI는 요청마다 다른 스레드에서 동작할 수 있으므로 필요
engine = create_engine(
    settings.SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)


# SQLite는 기본적으로 FK 제약(ON DELETE CASCADE 등)이 비활성화되어 있으므로
# 연결마다 PRAGMA foreign_keys=ON을 설정해 활성화
@event.listens_for(Engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


# 세션 팩토리 생성
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def get_db():
    """
    FastAPI 의존성 주입(Depends)에서 사용할 DB 세션 제공 함수.
    요청 처리 후 세션을 항상 닫아 커넥션 누수를 방지한다.
    """
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()