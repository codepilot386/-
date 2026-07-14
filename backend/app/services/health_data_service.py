"""
HealthData Service
경로: backend/app/services/health_data_service.py
"""
from typing import List
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.health_data import HealthData
from app.models.user import User
from app.schemas.health_data import HealthDataCreate, HealthDataUpdate
from app.repositories import health_data_repository as repo


def _get_and_verify(
    db: Session,
    health_data_id: int,
    current_user: User,
) -> HealthData:
    """
    건강 데이터 조회 + 소유권 검증
    - 존재하지 않으면 404
    - 다른 유저 데이터면 403
    """
    health_data = repo.get_health_data_by_id(db, health_data_id)

    if not health_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ID {health_data_id}에 해당하는 건강 데이터가 없습니다.",
        )

    if health_data.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="해당 데이터에 접근 권한이 없습니다.",
        )

    return health_data


def create_health_data(
    db: Session,
    data: HealthDataCreate,
    current_user: User,
) -> HealthData:
    """건강 데이터 생성 - user_id는 JWT에서 추출"""
    return repo.create_health_data(
        db=db,
        user_id=current_user.id,
        data=data,
    )


def get_my_health_data_list(
    db: Session,
    current_user: User,
) -> List[HealthData]:
    """내 건강 데이터 전체 목록"""
    return repo.get_health_data_by_user(
        db=db,
        user_id=current_user.id,
    )


def get_health_data(
    db: Session,
    health_data_id: int,
    current_user: User,
) -> HealthData:
    """건강 데이터 단건 조회"""
    return _get_and_verify(db, health_data_id, current_user)


def update_health_data(
    db: Session,
    health_data_id: int,
    data: HealthDataUpdate,
    current_user: User,
) -> HealthData:
    """건강 데이터 수정"""
    health_data = _get_and_verify(db, health_data_id, current_user)
    return repo.update_health_data(db=db, health_data=health_data, data=data)


def delete_health_data(
    db: Session,
    health_data_id: int,
    current_user: User,
) -> dict:
    """건강 데이터 삭제"""
    health_data = _get_and_verify(db, health_data_id, current_user)
    repo.delete_health_data(db=db, health_data=health_data)
    return {"message": f"건강 데이터(ID: {health_data_id})가 삭제되었습니다."}