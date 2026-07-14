# backend/app/services/simulation_result_service.py

from typing import List
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.simulation_result import SimulationResult
from app.models.user import User
from app.repositories.simulation_result_repository import simulation_result_repository
from app.schemas.simulation_result import SimulationResultCreate


class SimulationResultService:

    def _get_and_verify(
        self,
        db: Session,
        result_id: int,
        current_user: User,
    ) -> SimulationResult:
        """존재 여부 + 소유권 검증"""
        result = simulation_result_repository.get_by_id(db, result_id)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"ID '{result_id}'에 해당하는 시뮬레이션 결과를 찾을 수 없습니다.",
            )
        if result.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="해당 데이터에 접근할 권한이 없습니다.",
            )
        return result

    def create(
        self,
        db: Session,
        data: SimulationResultCreate,
        current_user: User,
    ) -> SimulationResult:
        """시뮬레이션 결과 생성"""
        return simulation_result_repository.create(
            db=db,
            user_id=current_user.id,
            data=data,
        )

    def get_my_list(
        self,
        db: Session,
        current_user: User,
    ) -> List[SimulationResult]:
        """내 시뮬레이션 결과 전체 조회"""
        return simulation_result_repository.get_by_user(
            db=db,
            user_id=current_user.id,
        )

    def get_one(
        self,
        db: Session,
        result_id: int,
        current_user: User,
    ) -> SimulationResult:
        """단건 조회"""
        return self._get_and_verify(db, result_id, current_user)

    def delete(
        self,
        db: Session,
        result_id: int,
        current_user: User,
    ) -> dict:
        """삭제"""
        result = self._get_and_verify(db, result_id, current_user)
        simulation_result_repository.delete(db=db, result=result)
        return {"message": f"시뮬레이션 결과(ID: {result_id})가 삭제되었습니다."}


simulation_result_service = SimulationResultService()