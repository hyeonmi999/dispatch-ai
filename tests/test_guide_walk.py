"""길안내의 걷는 구간 안내 (오정훈, 계획서 oh-evaluation.md Task E-13)

재현하는 문제: 현재 위치에서 길을 물으면 "가장 가까운 정류장은 A(약 58m)"라고만 하고,
실제로 타는 정류장 B까지 얼마나·어느 쪽으로·몇 분 걷는지, "약 20분" 중 걷는 시간이 얼마인지 알 수 없었음.
지금: 걷는 구간마다 한 줄(어디서 어디까지, 방향, 거리, 분)을 따로 적고, 소요 시간을 걷기·기다림·버스로 나눠 보여 줌.
"""
import datetime as dt
import math

import pandas as pd
import pytest

from app.config import GUIDE_WALK_M_PER_MIN
from app.core import agent
from app.domains.bus.guide import BusGuide, direction_of, walk_minutes

NOW = dt.datetime(2026, 11, 19, 10, 0)
LAT, LNG = 37.60, 127.00
M_PER_LNG = 111_320 * math.cos(math.radians(LAT))      # 이 위도에서 경도 1도의 길이(m)


@pytest.fixture()
def bus(client):
    from app.core.registry import registry
    return registry.get("bus")


def _stop(route, seq, name, east_m, north_m=0.0):
    """기준점에서 동쪽 east_m · 북쪽 north_m 떨어진 정류장"""
    return {"route": route, "seq": seq, "station_id": f"{route}-{seq}", "name": name,
            "lat": LAT + north_m / 111_320, "lng": LNG + east_m / M_PER_LNG, "direction": ""}


def _guide(bus, rows, routes):
    info = pd.DataFrame([{"route": r, "route_type": "지선", "company": "", "start": "", "end": "", "interval": 10.0,
                          "run_minutes": 30.0, "first_bus": "04:00", "last_bus": "23:59"} for r in routes])
    return BusGuide(bus.advisor, bus.dataset.routes, network=(pd.DataFrame(rows), info))


def _date(client):
    return client.get("/api/bus/meta").json()["dates"]["max_date"]


@pytest.mark.parametrize("east, north, expected", [
    (0, 100, "북쪽"), (100, 100, "북동쪽"), (100, 0, "동쪽"), (100, -100, "남동쪽"),
    (0, -100, "남쪽"), (-100, -100, "남서쪽"), (-100, 0, "서쪽"), (-100, 100, "북서쪽"),
])
def test_direction_is_one_of_eight(east, north, expected):
    to = _stop("X", 1, "곳", east, north)
    assert direction_of(LAT, LNG, to["lat"], to["lng"]) == expected


def test_direction_is_not_given_for_a_few_steps():
    to = _stop("X", 1, "곳", 10, 5)            # 약 11m: 좌표 오차로 방향이 뒤집힐 수 있는 거리
    assert direction_of(LAT, LNG, to["lat"], to["lng"]) is None
    assert walk_minutes(0) == 0 and walk_minutes(1) == 1 and walk_minutes(GUIDE_WALK_M_PER_MIN * 3) == 3


def test_walk_to_boarding_stop_is_told_apart_from_nearest_stop(client, bus):
    """재현: 가장 가까운 정류장(58m)만 말하고, 실제로 타는 정류장(북동쪽 약 280m)까지 걷는 내용이 없었음"""
    rows = [
        _stop("S1", 1, "코앞정류장", 50), _stop("S1", 2, "딴데로", 50, -2000),            # 가장 가깝지만 도착지로 안 감
        _stop("B1", 1, "타는곳", 200, 200), _stop("B1", 2, "중간", 3000, 200), _stop("B1", 3, "내리는곳", 6000, 200),
        _stop("D1", 1, "도착역", 6000, 400), _stop("D1", 2, "도착역다음", 9000, 400),      # 내려서 북쪽으로 200m
    ]
    guide = _guide(bus, rows, ("S1", "B1", "D1"))
    result = guide.find(dt.date.fromisoformat(_date(client)), 10, "도착역", lat=LAT, lng=LNG)

    origin = result["origin"]
    assert origin["stop"] == "코앞정류장" and origin["walk_m"] == 50
    assert origin["walk_min"] == 1 and origin["walk_dir"] == "동쪽"

    option = result["options"][0]
    leg = option["legs"][0]
    assert leg["board"]["name"] == "타는곳" and leg["alight"]["name"] == "내리는곳"
    assert leg["walk_m"] == 283 and leg["walk_dir"] == "북동쪽"                       # 동 200m · 북 200m
    assert leg["board_walk_min"] == math.ceil(283 / GUIDE_WALK_M_PER_MIN)
    assert leg["exit_walk_m"] == 200 and leg["exit_walk_dir"] == "북쪽"
    assert leg["exit_walk_min"] == math.ceil(200 / GUIDE_WALK_M_PER_MIN)
    assert leg["walk_min"] == leg["board_walk_min"] + leg["exit_walk_min"]            # 예전 필드는 그대로 (타러 + 내려서)
    # 소요 시간 내역: 셋을 더하면 전체
    assert option["walk_min"] == leg["walk_min"] and option["ride_min"] == leg["ride_min"] and option["wait_min"] >= 0
    assert option["total_min"] == option["walk_min"] + option["wait_min"] + option["ride_min"]
    # 계산 기준·출처는 값마다 따로
    assert [row["item"] for row in result["basis"]] == ["걷는 거리·시간", "기다리는 시간", "버스 타는 시간", "혼잡도", "추천 경로"]
    assert all(row["how"] and row["source"] for row in result["basis"])
    assert str(GUIDE_WALK_M_PER_MIN) in result["basis"][0]["how"] and "직선거리" in result["basis"][0]["how"]

    bus.__dict__["guide_engine"] = guide
    try:
        out = agent.run(bus, f"여기서 도착역 어떻게 가? {_date(client)} 10시", location={"lat": LAT, "lng": LNG}, now=NOW)
    finally:
        bus.__dict__.pop("guide_engine", None)
    answer = out["answer"]
    assert out["intent"] == "guide" and out["numbers_verified"] is True
    assert answer.startswith("🧭 현재 위치 → 도착역")                                 # 가장 가까운 정류장 이름을 출발지처럼 쓰지 않음
    assert "가장 가까운 정류장은 코앞정류장입니다 (동쪽으로 약 50m, 걸어서 약 1분)" in answer
    assert f"🚶 현재 위치 → 타는곳: 북동쪽으로 약 283m, 걸어서 약 {leg['board_walk_min']}분" in answer
    assert f"🚶 내리는곳 → 도착역: 북쪽으로 약 200m, 걸어서 약 {leg['exit_walk_min']}분" in answer
    assert f"(걷기 약 {option['walk_min']}분 + 기다림 약 {option['wait_min']}분 + 버스 약 {option['ride_min']}분)" in answer
    assert "직선거리" in answer and f"분당 {GUIDE_WALK_M_PER_MIN}m" in answer


def test_transfer_walk_starts_from_the_stop_where_you_got_off(client, bus):
    """갈아탈 때 걷는 구간은 '현재 위치'가 아니라 앞 구간에서 내린 정류장에서 시작"""
    rows = [
        _stop("A1", 1, "출발정류장", 0), _stop("A1", 2, "갈아타는곳", 3000), _stop("A1", 3, "에이종점", 6000),
        _stop("C1", 1, "길건너", 3000, 100), _stop("C1", 2, "도착정류장", 3000, 4000),     # 내린 곳에서 북쪽으로 100m
    ]
    guide = _guide(bus, rows, ("A1", "C1"))
    result = guide.find(dt.date.fromisoformat(_date(client)), 10, "도착정류장", origin="출발정류장")
    option = result["options"][0]
    first, second = option["legs"]
    assert option["kind"] == "transfer" and first["walk_m"] == 0 and first["walk_dir"] is None
    assert second["board"]["name"] == "길건너" and second["walk_m"] == 100 and second["walk_dir"] == "북쪽"
    assert option["total_min"] == option["walk_min"] + option["wait_min"] + option["ride_min"]
    assert result["origin"]["walk_min"] == 0 and result["origin"]["walk_dir"] is None      # 정류장 이름으로 출발

    bus.__dict__["guide_engine"] = guide
    try:
        out = agent.run(bus, f"출발정류장에서 도착정류장 어떻게 가? {_date(client)} 10시", now=NOW)
    finally:
        bus.__dict__.pop("guide_engine", None)
    assert "🚶 갈아타는곳 → 길건너: 북쪽으로 약 100m, 걸어서 약 2분" in out["answer"]
    assert "현재 위치" not in out["answer"] and out["numbers_verified"] is True


def test_far_from_any_stop_says_walk_time_is_not_counted(client, bus):
    """정류장이 걸어갈 거리 밖이면: 거리·걷는 시간을 알리고, 그 시간을 소요 시간에 넣지 않았다고 말함"""
    south = -60_000                              # 실제 노선 정류장이 없는 남쪽 60km 지점에서 (가장 가까운 정류장이 3km 밖)
    here = {"lat": LAT + south / 111_320, "lng": LNG}
    rows = [_stop("B1", 1, "먼정류장", 3000, south), _stop("B1", 2, "가는중", 6000, south), _stop("B1", 3, "도착정류장", 9000, south)]
    guide = _guide(bus, rows, ("B1",))
    result = guide.find(dt.date.fromisoformat(_date(client)), 10, "도착정류장", **here)
    origin, option = result["origin"], result["options"][0]
    # 위도가 달라 경도 1도의 길이가 조금 달라지므로 거리는 어림으로 확인
    assert origin["far"] is True and abs(origin["walk_m"] - 3000) < 50 and origin["walk_dir"] == "동쪽"
    assert origin["walk_min"] == math.ceil(origin["walk_m"] / GUIDE_WALK_M_PER_MIN)
    assert option["walk_min"] == 0 and option["legs"][0]["walk_dir"] is None            # 걷는 시간은 소요 시간에 없음

    bus.__dict__["guide_engine"] = guide
    try:
        out = agent.run(bus, f"여기서 도착정류장 어떻게 가? {_date(client)} 10시", location=here, now=NOW)
    finally:
        bus.__dict__.pop("guide_engine", None)
    assert f"동쪽으로 약 3.0km(걸어서 약 {origin['walk_min']}분)" in out["answer"]
    assert "소요 시간에 넣지 않았습니다" in out["answer"] and out["numbers_verified"] is True


@pytest.mark.parametrize("message, has_route, expected", [
    # 재현: "가는 버스"로 물으면 길안내가 아니라 규정 질문(근거 없음)으로 답했음 (추가 문제집 H20)
    ("미아사거리역에서 강남역 가는 버스 알려줘", False, "guide"),
    ("서울역 가는 버스 뭐 있어?", False, "guide"),
    ("강남역 가는 노선 알려줘", False, "guide"),
    # 노선번호를 말한 질문은 그 노선에 대한 질문이고, 규정·요금을 묻는 말은 길안내가 아님
    ("160번은 종로 가는 버스야?", True, None),
    ("가는 버스가 인가를 받아야 하나요?", False, "ask"),
    ("서울역 가는 버스 요금 얼마야?", False, None),
])
def test_bus_going_to_a_place_is_a_guide_question(message, has_route, expected):
    assert agent.classify(message, has_route) == expected


def test_places_are_read_from_bus_going_to_question():
    assert agent.extract_places("미아사거리역에서 강남역 가는 버스 알려줘") == {"origin": "미아사거리역", "destination": "강남역"}


def test_guide_api_keeps_walk_fields(client):
    """재현: 챗봇 답변에는 걷기 정보가 나오는데 /api/bus/guide 응답에서는 새 필드가 빠졌음 (응답 스키마에 없어서 걸러짐)"""
    meta = client.get("/api/bus/meta").json()
    route, date = meta["routes"][0]["route"], meta["dates"]["max_date"]
    stops = client.get(f"/api/bus/routes/{route}/geometry").json()["stops"]
    body = client.post("/api/bus/guide", json={"lat": stops[2]["lat"] + 0.001, "lng": stops[2]["lng"],
                                               "destination": stops[12]["name"], "date": date, "hour": 8}).json()
    assert {"walk_min", "walk_dir"} <= set(body["origin"])
    assert [row["item"] for row in body["basis"]][:1] == ["걷는 거리·시간"]
    option = body["options"][0]
    assert option["total_min"] == option["walk_min"] + option["wait_min"] + option["ride_min"]
    leg = option["legs"][0]
    assert {"board_walk_min", "walk_dir", "exit_walk_min", "exit_walk_dir"} <= set(leg)
    assert leg["walk_min"] == leg["board_walk_min"] + leg["exit_walk_min"] and leg["board_walk_min"] >= 1
