# backend/app/repositories/simulation_result_repository.py

from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.simulation_result import SimulationResult
from app.schemas.simulation_result import SimulationResultCreate


class SimulationResultRepository:

    def create(
        self,
        db: Session,
        user_id: int,
        data: SimulationResultCreate,
    ) -> SimulationResult:
        """시뮬레이션 결과 생성"""
        result = SimulationResult(
            user_id=user_id,
            **data.model_dump()
        )
        db.add(result)
        db.commit()
        db.refresh(result)
        return result

    def get_by_id(
        self,
        db: Session,
        result_id: int,
    ) -> Optional[SimulationResult]:
        """ID로 단건 조회"""
        return (
            db.query(SimulationResult)
            .filter(SimulationResult.id == result_id)
            .first()
        )

    def get_by_user(
        self,
        db: Session,
        user_id: int,
    ) -> List[SimulationResult]:
        """유저의 전체 시뮬레이션 결과 조회 (최신순)"""
        return (
            db.query(SimulationResult)
            .filter(SimulationResult.user_id == user_id)
            .order_by(SimulationResult.created_at.desc())
            .all()
        )

    def delete(
        self,
        db: Session,
        result: SimulationResult,
    ) -> None:
        """시뮬레이션 결과 삭제"""
        db.delete(result)
        db.commit()


simulation_result_repository = SimulationResultRepository()