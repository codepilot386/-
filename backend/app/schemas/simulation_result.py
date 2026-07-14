# backend/app/schemas/simulation_result.py

from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict


class SimulationResultCreate(BaseModel):
    """POST 요청 바디 - 건강 점수 시뮬레이션 결과 저장"""
    current_score: float = Field(..., ge=0, le=100, description="현재 건강 점수")
    score_6_month: float = Field(..., ge=0, le=100, description="6개월 후 예상 점수")
    score_1_year: float = Field(..., ge=0, le=100, description="1년 후 예상 점수")
    score_3_year: float = Field(..., ge=0, le=100, description="3년 후 예상 점수")


class SimulationResultResponse(BaseModel):
    """API 응답 바디"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    current_score: float
    score_6_month: float
    score_1_year: float
    score_3_year: float
    created_at: datetime