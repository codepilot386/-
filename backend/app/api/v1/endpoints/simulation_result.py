# backend/app/api/v1/endpoints/simulation_result.py

from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.simulation_result import SimulationResultCreate, SimulationResultResponse
from app.services.simulation_result_service import simulation_result_service

router = APIRouter(prefix="/simulation-results", tags=["Simulation Results"])


@router.post(
    "",
    response_model=SimulationResultResponse,
    status_code=status.HTTP_201_CREATED,
    summary="시뮬레이션 결과 저장",
)
def create_simulation_result(
    data: SimulationResultCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return simulation_result_service.create(
        db=db, data=data, current_user=current_user
    )


@router.get(
    "",
    response_model=List[SimulationResultResponse],
    summary="내 시뮬레이션 결과 전체 조회",
)
def get_my_simulation_results(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return simulation_result_service.get_my_list(
        db=db, current_user=current_user
    )


@router.get(
    "/{result_id}",
    response_model=SimulationResultResponse,
    summary="시뮬레이션 결과 단건 조회",
)
def get_simulation_result(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return simulation_result_service.get_one(
        db=db, result_id=result_id, current_user=current_user
    )


@router.delete(
    "/{result_id}",
    summary="시뮬레이션 결과 삭제",
)
def delete_simulation_result(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return simulation_result_service.delete(
        db=db, result_id=result_id, current_user=current_user
    )