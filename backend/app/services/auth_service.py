from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.core.security import verify_password
from app.core.jwt import create_access_token
from app.repositories.user_repository import get_user_by_email
from app.schemas.auth import TokenResponse


def login(
    db: Session,
    email: str,
    password: str,
) -> TokenResponse:

    user = get_user_by_email(db, email)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="이메일 또는 비밀번호가 올바르지 않습니다.",
        )

    if not verify_password(password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="이메일 또는 비밀번호가 올바르지 않습니다.",
        )

    access_token = create_access_token(
        payload={
            "user_id": user.id,
            "email": user.email,
        }
    )

    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
    )