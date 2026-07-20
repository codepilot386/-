# 🩺 AI 건강 디지털 트윈

사용자의 건강 데이터를 분석하고 미래 건강 상태를 시뮬레이션하는 웹 서비스

## 📌 프로젝트 소개

의료 IT공학과 1학년 여름방학 개인 프로젝트입니다.

건강 데이터를 입력하면
- 0~100점 건강 점수 자동 계산
- 항목별 분석 (BMI / 수면 / 운동 / 스트레스 / 수분 / 생활습관)
- 위험 요소 자동 감지
- 미래 건강 예측 (6개월 / 1년 / 3년 후)
- 레이더 차트 / 바 차트 시각화

## 🛠 기술 스택

**Backend**
- FastAPI, SQLAlchemy, SQLite, JWT, Pydantic

**Frontend**
- React, Vite, Axios, Chart.js, React Router

## ⚙️ 실행 방법

**백엔드**
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**프론트엔드**
```bash
cd frontend
npm install
npm run dev
```

**접속**

| 서비스 | URL |
|--------|-----|
| 프론트엔드 | http://localhost:5173 |
| Swagger 문서 | http://localhost:8000/docs |

## 🔑 주요 API

| Method | Endpoint | 설명 |
|--------|----------|------|
| POST | /api/v1/users/ | 회원가입 |
| POST | /api/v1/auth/login | 로그인 |
| GET | /api/v1/users/me | 내 정보 조회 |
| POST | /api/v1/health-data | 건강 데이터 저장 |
| GET | /api/v1/score/me | 건강 점수 계산 |

## 📊 건강 점수 계산 기준

| 항목 | 만점 | 기준 |
|------|------|------|
| BMI | 25점 | 18.5~24.9 정상 |
| 수면 | 20점 | 7~9시간 적정 |
| 운동 | 20점 | 주 150분 이상 |
| 스트레스 | 15점 | 낮을수록 높은 점수 |
| 수분 | 10점 | 1.5~3L 적정 |
| 생활습관 | 10점 | 흡연/음주/카페인 |

## 🎯 개발 배경

뷰웍스(의료 영상 기기 전문 기업) 취업을 목표로
의료 데이터 분석과 웹 개발 역량을 기르기 위해 제작했습니다.

## 👤 개발자

- 학교: 의료 IT공학과 1학년
- GitHub: [@codepilot386](https://github.com/codepilot386)