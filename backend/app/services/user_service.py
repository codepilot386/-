from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.core.security import hash_password
from app.repositories.user_repository import (
    get_user_by_id,
    get_user_by_email,
    create_user,
)
from app.schemas.user import UserCreate
from app.models.user import User


def register_user(db: Session, user_in: UserCreate) -> User:
    """
    회원가입 비즈니스 로직.
    1. 이메일 중복 체크
    2. 비밀번호 해싱
    3. DB에 사용자 저장
    """
    existing_user = get_user_by_email(db, user_in.email)
    if existing_user is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="이미 가입된 이메일입니다.",
        )

    hashed_password = hash_password(user_in.password)
    new_user = create_user(db, user_in, hashed_password)
    return new_user


def get_user_by_id_or_404(db: Session, user_id: int) -> User:
    """
    ID로 사용자를 조회한다. 존재하지 않으면 404 예외를 발생시킨다.
    """
    user = get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="사용자를 찾을 수 없습니다.",
        )
    return user