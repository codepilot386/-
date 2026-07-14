# backend/app/models/health_data.py

import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base


class HealthData(Base):
    __tablename__ = "health_data"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)

    # 기본 정보
    age = Column(Integer, nullable=False)
    gender = Column(String(10), nullable=False)        # male | female | other
    height = Column(Float, nullable=False)              # cm
    weight = Column(Float, nullable=False)              # kg

    # 생활습관 정보
    sleep_hours = Column(Float, nullable=False)         # 시간/일
    exercise_count = Column(Integer, nullable=False, default=0)    # 회/주
    exercise_minutes = Column(Integer, nullable=False, default=0)  # 분/회
    stress_level = Column(Integer, nullable=False, default=3)      # 1~5
    water_intake = Column(Float, nullable=False, default=0)        # L/일

    # 선택 정보
    smoking = Column(Boolean, nullable=False, default=False)
    drinking = Column(Boolean, nullable=False, default=False)
    caffeine_mg = Column(Float, nullable=True)          # mg/일 ← 추가

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # 관계
    user = relationship("User", back_populates="health_data")
    def __repr__(self):
        return f"<HealthData id={self.id} user_id={self.user_id}>"