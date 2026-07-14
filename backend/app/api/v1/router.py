"""
API v1 라우터
경로: backend/app/api/v1/router.py
"""
from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, health_data, simulation_result, score

api_router = APIRouter()

# 인증 — POST /api/v1/auth/login
api_router.include_router(auth.router)

# 유저 — GET /api/v1/users/me
api_router.include_router(users.router)

# 건강 데이터 — CRUD /api/v1/health-data
api_router.include_router(health_data.router)
api_router.include_router(simulation_result.router)
api_router.include_router(score.router)