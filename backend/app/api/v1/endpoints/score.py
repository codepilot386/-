# backend/app/api/v1/endpoints/score.py
"""
건강 점수 계산 API
-----------------------------------------------------------
GET  /api/v1/score/me
     → 로그인한 유저의 최신 건강 데이터로 점수 계산

POST /api/v1/score/calculate
     → 직접 입력한 데이터로 점수 계산 (저장 없이 즉시 반환)
-----------------------------------------------------------
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.health_score import calculate_health_score
from app.db.session import get_db
from app.models.user import User
from app.repositories.health_data_repository import get_health_data_by_user
from app.schemas.health_data import HealthDataCreate

router = APIRouter(prefix="/score", tags=["Health Score"])


@router.get(
    "/me",
    summary="내 건강 점수 조회",
    description="로그인한 유저의 가장 최근 건강 데이터를 기반으로 건강 점수를 계산합니다.",
)
def get_my_score(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    반환값:
    - total_score: 0~100점
    - grade: 매우건강 / 양호 / 주의 / 위험
    - bmi: BMI 수치
    - breakdown: 항목별 점수 상세
    - risk_factors: 위험 요소 목록
    - simulation: 6개월·1년·3년 후 예측
    """
    # 가장 최근 건강 데이터 조회
    records = get_health_data_by_user(db, current_user.id)
    if not records:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="건강 데이터가 없습니다. 먼저 건강 데이터를 입력해주세요.",
        )

    # 최신 데이터 1개 사용
    latest = records[0]
    data = {
        "height": latest.height,
        "weight": latest.weight,
        "sleep_hours": latest.sleep_hours,
        "exercise_count": latest.exercise_count,
        "exercise_minutes": latest.exercise_minutes,
        "stress_level": latest.stress_level,
        "water_intake": latest.water_intake,
        "smoking": latest.smoking,
        "drinking": latest.drinking,
        "caffeine_mg": latest.caffeine_mg or 0,
    }

    return calculate_health_score(data)


@router.post(
    "/calculate",
    summary="건강 점수 즉시 계산",
    description="입력한 건강 데이터로 즉시 점수를 계산합니다. DB에 저장되지 않습니다.",
)
def calculate_score(
    data: HealthDataCreate,
    current_user: User = Depends(get_current_user),
):
    """
    건강 데이터를 저장하지 않고 바로 점수 계산 결과만 반환합니다.
    프론트엔드에서 실시간 미리보기 용도로 활용하세요.
    """
    return calculate_health_score(data.model_dump())