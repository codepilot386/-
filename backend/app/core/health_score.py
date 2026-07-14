# backend/app/core/health_score.py
"""
건강 점수 계산 모듈
-----------------------------------------------------------
입력된 건강 데이터를 기반으로 0~100점 사이의 건강 점수를 산출합니다.
의료적 진단이 아닌 참고용 지표입니다.

가중치 구성 (총 100점)
  BMI         : 25점
  수면         : 20점
  운동         : 20점
  스트레스      : 15점
  수분 섭취     : 10점
  생활습관      : 10점
-----------------------------------------------------------
"""


# ─────────────────────────────────────────────
# BMI 계산
# ─────────────────────────────────────────────
def calc_bmi(height_cm: float, weight_kg: float) -> float:
    """키(cm)와 몸무게(kg)로 BMI 계산"""
    if height_cm <= 0:
        return 0.0
    h = height_cm / 100
    return round(weight_kg / (h * h), 1)


# ─────────────────────────────────────────────
# 항목별 점수 계산
# ─────────────────────────────────────────────
def _score_bmi(bmi: float) -> dict:
    """BMI 점수 (25점 만점)"""
    if 18.5 <= bmi <= 24.9:
        return {"score": 25, "label": "정상"}
    elif 17.0 <= bmi < 18.5:
        return {"score": 18, "label": "저체중 경향"}
    elif 25.0 <= bmi <= 27.0:
        return {"score": 18, "label": "과체중 경향"}
    elif 27.0 < bmi <= 30.0:
        return {"score": 12, "label": "과체중"}
    elif bmi < 17.0:
        return {"score": 8, "label": "저체중"}
    else:
        return {"score": 5, "label": "비만"}


def _score_sleep(hours: float) -> dict:
    """수면 점수 (20점 만점)"""
    if 7.0 <= hours <= 9.0:
        return {"score": 20, "label": "적정"}
    elif 6.0 <= hours < 7.0:
        return {"score": 15, "label": "약간 부족"}
    elif 9.0 < hours <= 10.0:
        return {"score": 15, "label": "약간 과다"}
    elif 5.0 <= hours < 6.0:
        return {"score": 8, "label": "부족"}
    elif hours > 10.0:
        return {"score": 8, "label": "과다"}
    else:
        return {"score": 3, "label": "심각한 부족"}


def _score_exercise(count: int, minutes: int) -> dict:
    """운동 점수 (20점 만점) - 주간 총 운동 시간 기준"""
    weekly_minutes = count * minutes
    if weekly_minutes >= 150:
        return {"score": 20, "label": "충분"}
    elif weekly_minutes >= 90:
        return {"score": 14, "label": "보통"}
    elif weekly_minutes >= 30:
        return {"score": 8, "label": "부족"}
    else:
        return {"score": 2, "label": "매우 부족"}


def _score_stress(level: int) -> dict:
    """스트레스 점수 (15점 만점) - level: 1(낮음) ~ 5(높음)"""
    score_map = {1: 15, 2: 12, 3: 8, 4: 4, 5: 1}
    label_map = {
        1: "매우 낮음",
        2: "낮음",
        3: "보통",
        4: "높음",
        5: "매우 높음",
    }
    return {
        "score": score_map.get(level, 8),
        "label": label_map.get(level, "보통"),
    }


def _score_water(liters: float) -> dict:
    """수분 섭취 점수 (10점 만점)"""
    if 1.5 <= liters <= 3.0:
        return {"score": 10, "label": "충분"}
    elif 1.0 <= liters < 1.5:
        return {"score": 6, "label": "약간 부족"}
    elif liters > 3.0:
        return {"score": 7, "label": "과다"}
    else:
        return {"score": 2, "label": "부족"}


def _score_lifestyle(smoking: bool, drinking: bool, caffeine_mg: float) -> dict:
    """생활습관 점수 (10점 만점)"""
    score = 10
    if smoking:
        score -= 5
    if drinking:
        score -= 2
    if caffeine_mg and caffeine_mg > 400:
        score -= 3
    return {
        "score": max(score, 0),
        "label": "흡연 영향 있음" if smoking else "양호",
    }


# ─────────────────────────────────────────────
# 등급 판정
# ─────────────────────────────────────────────
def get_grade(score: int) -> dict:
    """점수 기반 건강 등급 반환"""
    if score >= 85:
        return {"grade": "매우 건강", "color": "#22C55E"}
    elif score >= 70:
        return {"grade": "양호", "color": "#3B82F6"}
    elif score >= 50:
        return {"grade": "주의", "color": "#F59E0B"}
    else:
        return {"grade": "위험", "color": "#EF4444"}


# ─────────────────────────────────────────────
# 위험 요소 분석
# ─────────────────────────────────────────────
def get_risk_factors(data: dict) -> list:
    """건강 데이터에서 위험 요소 추출"""
    risks = []
    bmi = calc_bmi(data.get("height", 0), data.get("weight", 0))

    if bmi >= 27:
        risks.append("체중(비만) 관리가 필요합니다.")
    if bmi > 0 and bmi < 18.5:
        risks.append("저체중 상태로 영양 보충이 필요합니다.")
    if data.get("sleep_hours", 0) < 6:
        risks.append("수면 시간이 부족합니다.")
    weekly = data.get("exercise_count", 0) * data.get("exercise_minutes", 0)
    if weekly < 90:
        risks.append("운동량이 권장 수준보다 적습니다.")
    if data.get("stress_level", 3) >= 4:
        risks.append("스트레스 수준이 높습니다.")
    if data.get("water_intake", 0) < 1.0:
        risks.append("수분 섭취가 부족합니다.")
    if data.get("smoking"):
        risks.append("흡연은 심혈관·호흡기 건강에 위험합니다.")
    if data.get("drinking"):
        risks.append("음주가 건강 점수에 영향을 주고 있습니다.")
    if data.get("caffeine_mg") and data["caffeine_mg"] > 400:
        risks.append("카페인 섭취량이 권장량을 초과합니다.")
    if not risks:
        risks.append("특별한 위험 요소가 발견되지 않았습니다.")
    return risks


# ─────────────────────────────────────────────
# 미래 건강 시뮬레이션
# ─────────────────────────────────────────────
def simulate_future(data: dict, total_score: int) -> list:
    """
    현재 습관 유지 시 6개월·1년·3년 후 건강 점수 예측
    - 점수가 낮을수록 시간이 지나며 더 악화되는 방향으로 모델링
    - 점수가 높을수록 약간 개선되는 방향으로 모델링
    """
    # 70점 기준으로 월별 트렌드 계산
    monthly_trend = (70 - total_score) * -0.04

    # 체중 변화 트렌드 (kg/월)
    weight_trend = 0.0
    weekly_minutes = data.get("exercise_count", 0) * data.get("exercise_minutes", 0)
    if weekly_minutes < 90:
        weight_trend += 0.3
    if weekly_minutes >= 150:
        weight_trend -= 0.2
    if data.get("stress_level", 3) >= 4:
        weight_trend += 0.15
    if data.get("sleep_hours", 7) < 6:
        weight_trend += 0.1

    periods = [
        {"key": "6m", "label": "6개월 후", "months": 6},
        {"key": "1y", "label": "1년 후", "months": 12},
        {"key": "3y", "label": "3년 후", "months": 36},
    ]

    results = []
    for p in periods:
        months = p["months"]
        projected_score = max(0, min(100, round(total_score + monthly_trend * months)))
        weight_change = round(weight_trend * months, 1)
        projected_weight = round(data.get("weight", 70) + weight_change, 1)
        bmi = calc_bmi(data.get("height", 170), projected_weight)

        results.append({
            "period": p["label"],
            "key": p["key"],
            "projected_score": projected_score,
            "score_delta": projected_score - total_score,
            "projected_weight": projected_weight,
            "weight_change": weight_change,
            "projected_bmi": round(bmi, 1),
            "trend": "악화" if projected_score < total_score else "개선" if projected_score > total_score else "유지",
        })

    return results


# ─────────────────────────────────────────────
# 메인 함수: 전체 건강 점수 계산
# ─────────────────────────────────────────────
def calculate_health_score(data: dict) -> dict:
    """
    건강 데이터를 입력받아 전체 분석 결과를 반환합니다.

    Args:
        data: 건강 데이터 딕셔너리
    Returns:
        {
            total_score, grade, color,
            breakdown, risk_factors, bmi,
            simulation
        }
    """
    bmi = calc_bmi(data.get("height", 0), data.get("weight", 0))

    bmi_result = _score_bmi(bmi)
    sleep_result = _score_sleep(data.get("sleep_hours", 0))
    exercise_result = _score_exercise(
        data.get("exercise_count", 0),
        data.get("exercise_minutes", 0),
    )
    stress_result = _score_stress(data.get("stress_level", 3))
    water_result = _score_water(data.get("water_intake", 0))
    lifestyle_result = _score_lifestyle(
        data.get("smoking", False),
        data.get("drinking", False),
        data.get("caffeine_mg") or 0,
    )

    total_score = (
        bmi_result["score"]
        + sleep_result["score"]
        + exercise_result["score"]
        + stress_result["score"]
        + water_result["score"]
        + lifestyle_result["score"]
    )

    grade_info = get_grade(total_score)
    risk_factors = get_risk_factors(data)
    simulation = simulate_future(data, total_score)

    return {
        "total_score": total_score,
        "grade": grade_info["grade"],
        "color": grade_info["color"],
        "bmi": bmi,
        "breakdown": {
            "bmi": {**bmi_result, "max": 25, "value": bmi},
            "sleep": {**sleep_result, "max": 20, "value": data.get("sleep_hours")},
            "exercise": {
                **exercise_result,
                "max": 20,
                "value": f"{data.get('exercise_count')}회 x {data.get('exercise_minutes')}분",
            },
            "stress": {**stress_result, "max": 15, "value": data.get("stress_level")},
            "water": {**water_result, "max": 10, "value": data.get("water_intake")},
            "lifestyle": {**lifestyle_result, "max": 10},
        },
        "risk_factors": risk_factors,
        "simulation": simulation,
    }