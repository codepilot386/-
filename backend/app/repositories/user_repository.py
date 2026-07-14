from typing import Optional

from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate


def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    """
    ID로 사용자를 조회한다.
    """
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """
    이메일로 사용자를 조회한다. 이메일 중복 체크에 사용된다.
    """
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, user_in: UserCreate, hashed_password: str) -> User:
    """
    새로운 사용자를 생성하여 DB에 저장한다.
    비밀번호는 이미 해싱된 값을 전달받는다.
    """
    db_user = User(
        name=user_in.name,
        email=user_in.email,
        password=hashed_password,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user