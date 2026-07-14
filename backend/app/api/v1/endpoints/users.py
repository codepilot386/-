from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=UserResponse, summary="회원가입")
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    from app.services.user_service import register_user
    return register_user(db, user_in)

@router.get("/me", response_model=UserResponse, summary="현재 로그인한 사용자 조회")
def get_me(current_user: User = Depends(get_current_user)):
    return current_user



   