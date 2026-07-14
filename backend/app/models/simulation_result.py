from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.base import Base


class SimulationResult(Base):
    __tablename__ = "simulation_results"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)

    current_score = Column(Float, nullable=False)
    score_6_month = Column(Float, nullable=False)
    score_1_year = Column(Float, nullable=False)
    score_3_year = Column(Float, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    user = relationship(
        "User",
        back_populates="simulation_results",
    )

    def __repr__(self):
        return f"<SimulationResult(id={self.id}, user_id={self.user_id}, created_at={self.created_at})>"