"""
HealthData Pydantic 스키마
경로: backend/app/schemas/health_data.py
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class HealthDataBase(BaseModel):
    """공통 필드 베이스"""
    age: int = Field(..., ge=1, le=120, description="나이")
    gender: str = Field(..., description="성별: male / female / other")
    height: float = Field(..., gt=0, description="키 (cm)")
    weight: float = Field(..., gt=0, description="몸무게 (kg)")
    sleep_hours: float = Field(..., ge=0, le=24, description="수면 시간")
    exercise_count: int = Field(..., ge=0, le=7, description="주간 운동 횟수")
    exercise_minutes: int = Field(..., ge=0, description="1회 운동 시간 (분)")
    stress_level: int = Field(..., ge=1, le=5, description="스트레스 수준 1~5")
    water_intake: float = Field(..., ge=0, description="수분 섭취량 (L)")
    smoking: bool = Field(default=False, description="흡연 여부")
    drinking: bool = Field(default=False, description="음주 여부")
    caffeine_mg: Optional[float] = Field(default=None, description="카페인 (mg)")


class HealthDataCreate(HealthDataBase):
    """POST 요청 바디 - 모든 필드 필수"""
    pass


class HealthDataUpdate(BaseModel):
    """PUT 요청 바디 - 모든 필드 Optional (일부만 수정 가능)"""
    age: Optional[int] = Field(default=None, ge=1, le=120)
    gender: Optional[str] = Field(default=None)
    height: Optional[float] = Field(default=None, gt=0)
    weight: Optional[float] = Field(default=None, gt=0)
    sleep_hours: Optional[float] = Field(default=None, ge=0, le=24)
    exercise_count: Optional[int] = Field(default=None, ge=0, le=7)
    exercise_minutes: Optional[int] = Field(default=None, ge=0)
    stress_level: Optional[int] = Field(default=None, ge=1, le=5)
    water_intake: Optional[float] = Field(default=None, ge=0)
    smoking: Optional[bool] = Field(default=None)
    drinking: Optional[bool] = Field(default=None)
    caffeine_mg: Optional[float] = Field(default=None)


class HealthDataResponse(HealthDataBase):
    """API 응답 바디"""
    id: str
    user_id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True