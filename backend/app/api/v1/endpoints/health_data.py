"""
HealthData API 엔드포인트
경로: backend/app/api/v1/endpoints/health_data.py
"""
from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.health_data import (
    HealthDataCreate,
    HealthDataUpdate,
    HealthDataResponse,
)
from app.services import health_data_service as service

router = APIRouter(prefix="/health-data", tags=["Health Data"])


@router.post(
    "",
    response_model=HealthDataResponse,
    status_code=status.HTTP_201_CREATED,
    summary="건강 데이터 생성",
    description="로그인한 사용자의 건강 데이터를 새로 생성합니다.",
)
def create_health_data(
    data: HealthDataCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return service.create_health_data(
        db=db,
        data=data,
        current_user=current_user,
    )


@router.get(
    "",
    response_model=List[HealthDataResponse],
    summary="내 건강 데이터 목록 조회",
    description="로그인한 사용자의 건강 데이터 전체 목록을 반환합니다.",
)
def get_my_health_data_list(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return service.get_my_health_data_list(
        db=db,
        current_user=current_user,
    )


@router.get(
    "/{health_data_id}",
    response_model=HealthDataResponse,
    summary="건강 데이터 단건 조회",
    description="ID로 건강 데이터 단건을 조회합니다. 본인 데이터만 조회 가능합니다.",
)
def get_health_data(
    health_data_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return service.get_health_data(
        db=db,
        health_data_id=health_data_id,
        current_user=current_user,
    )


@router.put(
    "/{health_data_id}",
    response_model=HealthDataResponse,
    summary="건강 데이터 수정",
    description="건강 데이터를 수정합니다. 보낸 필드만 수정되고 나머지는 유지됩니다.",
)
def update_health_data(
    health_data_id: int,
    data: HealthDataUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return service.update_health_data(
        db=db,
        health_data_id=health_data_id,
        data=data,
        current_user=current_user,
    )


@router.delete(
    "/{health_data_id}",
    summary="건강 데이터 삭제",
    description="건강 데이터를 삭제합니다. 본인 데이터만 삭제 가능합니다.",
)
def delete_health_data(
    health_data_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return service.delete_health_data(
        db=db,
        health_data_id=health_data_id,
        current_user=current_user,
    )