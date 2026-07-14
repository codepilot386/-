"""
HealthData Repository
경로: backend/app/repositories/health_data_repository.py
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.health_data import HealthData
from app.schemas.health_data import HealthDataCreate, HealthDataUpdate


def create_health_data(
    db: Session,
    user_id: int,
    data: HealthDataCreate,
) -> HealthData:
    """건강 데이터 생성"""
    health_data = HealthData(
        user_id=user_id,
        **data.model_dump()
    )
    db.add(health_data)
    db.commit()
    db.refresh(health_data)
    return health_data


def get_health_data_by_id(
    db: Session,
    health_data_id: int,
) -> Optional[HealthData]:
    """ID로 단건 조회"""
    return (
        db.query(HealthData)
        .filter(HealthData.id == health_data_id)
        .first()
    )


def get_health_data_by_user(
    db: Session,
    user_id: int,
) -> List[HealthData]:
    """유저의 전체 건강 데이터 목록 조회 (최신순)"""
    return (
        db.query(HealthData)
        .filter(HealthData.user_id == user_id)
        .order_by(HealthData.created_at.desc())
        .all()
    )


def update_health_data(
    db: Session,
    health_data: HealthData,
    data: HealthDataUpdate,
) -> HealthData:
    """건강 데이터 수정 (None 필드는 기존값 유지)"""
    update_fields = data.model_dump(exclude_none=True)
    for field, value in update_fields.items():
        setattr(health_data, field, value)
    db.commit()
    db.refresh(health_data)
    return health_data


def delete_health_data(
    db: Session,
    health_data: HealthData,
) -> None:
    """건강 데이터 삭제"""
    db.delete(health_data)
    db.commit()