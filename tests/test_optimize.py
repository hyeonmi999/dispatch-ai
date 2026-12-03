# 전 노선 배차 최적화 테스트 (F-13)
import pandas as pd
import pytest

from app.config import BUS_CAPACITY, BUS_OPT_WEIGHTS, CONGESTION_TARGET
from app.domains.bus.optimizer import (
    LIMIT_FLEET, LIMIT_INTERVAL, _checkpoints, _on_road, _overload, build_result, solve_cpsat, solve_greedy,
)

PER_BUS = CONGESTION_TARGET * BUS_CAPACITY      # 버스 1대가 목표 혼잡도로 태우는 승객 수


def _route(current: dict[int, int], onboard: dict[int, float], fleet: int, run_minutes: int = 120,
           low: int = 4, high: int = 15, fleet_margin: int = 0) -> dict:
    """시간별 현행 운행횟수와, 최적화 대상 시간대의 최대 혼잡 구간 재차인원으로 노선 하나를 만듦

    fleet_margin 기본 0: 아래 테스트들은 한도 계산 자체를 보므로 서비스 여유(BUS_OPT_FLEET_MARGIN)를 빼지 않음
    """
    trips = [current.get(h, 0) for h in range(24)]
    cells = {h: {"current": trips[h], "low": min(low, trips[h]), "high": max(high, trips[h]),
                 "onboard": float(load), "ratio": 1.0} for h, load in onboard.items()}
    return {"current": trips, "cells": cells, "fleet": fleet, "fleet_estimated": False, "run_minutes": run_minutes,
            "fleet_margin": fleet_margin}


def _inputs(**routes) -> dict:
    return {"routes": routes, "skipped": [], "daytype": "weekday", "is_forecast": False,
            "date": pd.Timestamp("2026-10-20")}


def _cost(inputs: dict, plan: dict, weights: dict) -> float:
    total = 0.0
    for (route, hour), trips in plan.items():
        cell = inputs["routes"][route]["cells"][hour]
        total += (weights["overload"] * _overload(cell, trips) + weights["trips"] * trips
                  + weights["change"] * abs(trips - cell["current"]))
    return total


def _max_on_road(route: dict, plan: dict, name: str) -> float:
    trips = route["current"].copy()
    for hour in route["cells"]:
        trips[hour] = plan[name, hour]
    return max(_on_road(trips, route["run_minutes"], m) for m in _checkpoints(route["run_minutes"], sorted(route["cells"])))


def test_on_road_equals_trips_times_run_time_when_steady():
    """운행횟수가 계속 같으면 도로 위 버스 = 운행횟수 × 운행시간 ÷ 60"""
    trips = [6] * 24
    assert _on_road(trips, run_minutes=150, at_minute=12 * 60) == pytest.approx(6 * 150 / 60)


@pytest.mark.parametrize("solver", [solve_cpsat, solve_greedy])
def test_adds_trips_until_overload_is_gone(solver):
    # 준비: 8시에 6회 운행, 최대 혼잡 구간에 10대 분량의 승객. 버스는 넉넉함
    inputs = _inputs(r1=_route({7: 6, 8: 6, 9: 6}, {8: PER_BUS * 10}, fleet=100))

    # 실행
    plan, _ = solver(inputs, BUS_OPT_WEIGHTS)

    # 확인: 딱 필요한 만큼(10회)만 늘림
    assert plan["r1", 8] == 10
    assert _overload(inputs["routes"]["r1"]["cells"][8], plan["r1", 8]) == 0


@pytest.mark.parametrize("solver", [solve_cpsat, solve_greedy])
def test_fleet_margin_keeps_spare_buses_but_not_below_current(solver):
    """인가대수 여유: 서비스 기본값(fleet_margin 없음)이면 BUS_OPT_FLEET_MARGIN대를 남김. 현행이 이미 더 쓰면 현행까지"""
    from app.config import BUS_OPT_FLEET_MARGIN
    current = {h: 8 for h in range(5, 12)}                 # 2시간 운행 → 지금 16대 사용
    r1 = _route(current, {h: PER_BUS * 12 for h in (7, 8, 9)}, fleet=20)
    del r1["fleet_margin"]
    plan, _ = solver(_inputs(r1=r1), BUS_OPT_WEIGHTS)
    assert _max_on_road(r1, plan, "r1") <= 20 - BUS_OPT_FLEET_MARGIN + 1e-6
    assert r1["fleet"] == 20                                 # 응답·채점용 인가대수는 그대로

    tight = _route(current, {h: PER_BUS * 12 for h in (7, 8, 9)}, fleet=17, fleet_margin=BUS_OPT_FLEET_MARGIN)
    plan, _ = solver(_inputs(r1=tight), BUS_OPT_WEIGHTS)     # 한도 15 < 현행 16 → 현행 수준까지는 허용, 줄이지 않음
    assert _max_on_road(tight, plan, "r1") <= 16 + 1e-6
    assert all(plan["r1", h] >= 8 for h in (7, 8, 9))


@pytest.mark.parametrize("solver", [solve_cpsat, solve_greedy])
def test_never_exceeds_fleet(solver):
    # 준비: 운행시간 2시간, 버스 20대. 7~9시 모두 승객이 넘쳐 12회씩 필요하지만 그러면 24대가 필요함
    current = {h: 8 for h in range(5, 12)}
    inputs = _inputs(r1=_route(current, {h: PER_BUS * 12 for h in (7, 8, 9)}, fleet=20))

    # 실행
    plan, _ = solver(inputs, BUS_OPT_WEIGHTS)

    # 확인: 늘리긴 하되 도로 위 버스는 인가대수 이하
    route = inputs["routes"]["r1"]
    assert sum(plan["r1", h] for h in (7, 8, 9)) > 24
    assert _max_on_road(route, plan, "r1") <= route["fleet"] + 1e-6


def test_respects_interval_limits_and_reports_reason():
    # 준비: 최소 배차간격 5분(시간당 12회)이 한계인데 승객은 15대 분량
    inputs = _inputs(r1=_route({8: 8}, {8: PER_BUS * 15}, fleet=100, high=12))

    # 실행
    plan, status = solve_cpsat(inputs, BUS_OPT_WEIGHTS)
    result = build_result(inputs, plan, BUS_OPT_WEIGHTS, "cpsat", status, 0.0)

    # 확인: 12회에서 멈추고, 못 늘린 이유를 알려 줌
    assert plan["r1", 8] == 12
    assert result["plan"][0]["limited_by"] == LIMIT_INTERVAL
    assert result["binding"] == [f"r1번 8시: {LIMIT_INTERVAL}"]
    assert result["plan"][0]["action"] == "increase" and result["cut_notice"] is None
    assert result["needs_review"] is True


def test_reports_fleet_limit():
    # 준비: 버스 16대, 운행시간 2시간 → 시간당 8회가 한계. 지금 8회인데 승객은 더 많음
    inputs = _inputs(r1=_route({h: 8 for h in range(5, 12)}, {8: PER_BUS * 11}, fleet=16))

    # 실행
    plan, status = solve_cpsat(inputs, BUS_OPT_WEIGHTS)
    result = build_result(inputs, plan, BUS_OPT_WEIGHTS, "cpsat", status, 0.0)

    # 확인
    assert plan["r1", 8] == 8
    assert result["plan"][0]["limited_by"] == LIMIT_FLEET
    assert result["kpi"]["extra_trips"] == 0


def test_keeps_current_when_not_crowded():
    # 준비: 승객이 적음 (현행 8회, 필요는 3대 분량)
    inputs = _inputs(r1=_route({8: 8}, {8: PER_BUS * 3}, fleet=100))

    # 실행: 바꾸는 비용을 둔 설정(증차만)과 기본 설정(감차 허용)
    keep, _ = solve_cpsat(inputs, {"overload": 10, "trips": 1, "change": 1})
    cut, status = solve_cpsat(inputs, BUS_OPT_WEIGHTS)
    result = build_result(inputs, cut, BUS_OPT_WEIGHTS, "cpsat", status, 0.0)

    # 확인: 증차만 설정은 현행 유지, 기본 설정은 배차간격 하한(시간당 4회)까지 줄이고 감차 안내를 붙임
    assert BUS_OPT_WEIGHTS["change"] == 0
    assert keep["r1", 8] == 8
    assert cut["r1", 8] == 4
    assert result["plan"][0]["action"] == "decrease" and result["kpi"]["decreased"] == 1
    assert result["cut_notice"] and result["needs_review"] is True


def test_cut_never_makes_a_cell_crowded():
    # 준비: 현행 12회, 승객은 6.4대 분량 → 7회면 목표 혼잡도 안, 6회면 넘음
    inputs = _inputs(r1=_route({8: 12}, {8: PER_BUS * 6.4}, fleet=100))

    # 실행
    plan, _ = solve_cpsat(inputs, BUS_OPT_WEIGHTS)

    # 확인: 과밀이 생기지 않는 선까지만 줄임
    assert plan["r1", 8] == 7
    assert _overload(inputs["routes"]["r1"]["cells"][8], plan["r1", 8]) == 0


def test_scarce_buses_go_to_the_more_crowded_hour():
    # 준비: 버스 17대(지금 16대 사용)라 한 회만 더 보낼 수 있고, 8시가 7시보다 훨씬 붐빔
    current = {h: 8 for h in range(5, 12)}
    inputs = _inputs(r1=_route(current, {7: PER_BUS * 8.5, 8: PER_BUS * 11}, fleet=17))

    # 실행
    plan, _ = solve_cpsat(inputs, BUS_OPT_WEIGHTS)

    # 확인
    assert plan["r1", 8] > plan["r1", 7] and plan["r1", 7] == 8


def test_cpsat_is_never_worse_than_greedy():
    # 준비: 노선 2개, 버스가 빠듯한 아침 시간대
    current = {h: 7 for h in range(5, 12)}
    inputs = _inputs(
        r1=_route(current, {6: PER_BUS * 9, 7: PER_BUS * 12, 8: PER_BUS * 10}, fleet=17),
        r2=_route(current, {6: PER_BUS * 5, 7: PER_BUS * 9, 8: PER_BUS * 13}, fleet=18, run_minutes=150),
    )

    # 실행
    best, status = solve_cpsat(inputs, BUS_OPT_WEIGHTS)
    greedy, _ = solve_greedy(inputs, BUS_OPT_WEIGHTS)

    # 확인
    assert status == "optimal"
    assert _cost(inputs, best, BUS_OPT_WEIGHTS) <= _cost(inputs, greedy, BUS_OPT_WEIGHTS) + 1e-6


# --------------------------------------------------
# API
# --------------------------------------------------

def _meta(client) -> dict:
    return client.get("/api/bus/meta").json()


def test_optimize_api(client):
    # 준비
    meta = _meta(client)
    hours = [7, 8, 9]

    # 실행
    r = client.post("/api/bus/optimize", json={"date": meta["dates"]["max_date"], "hours": hours})

    # 확인
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["needs_review"] is True and body["status"] == "optimal" and body["assumption"]
    assert {i["route"] for i in body["plan"]} == {x["route"] for x in meta["routes"]}
    assert {i["hour"] for i in body["plan"]} <= set(hours)
    assert body["kpi"]["overcrowded_after"] <= body["kpi"]["overcrowded_before"]
    assert body["kpi"]["extra_trips"] == sum(i["change"] for i in body["plan"])
    assert body["kpi"]["increased"] + body["kpi"]["decreased"] == body["kpi"]["changed"]
    assert body["weights"]["change"] == 0                   # 기본은 감차 허용
    assert (body["cut_notice"] is not None) == (body["kpi"]["decreased"] > 0)
    for item in body["plan"]:
        assert item["recommended_trips"] >= 1
        if item["change"] > 0:                      # 늘린 곳은 인가대수 안이어야 함
            assert item["buses_needed"] <= item["fleet"]
            assert item["upper_congestion_after"] < item["upper_congestion_before"]


@pytest.mark.parametrize("payload", [
    {"hours": [24]},                                  # 없는 시간대
    {"hours": []},                                    # 시간대를 고르지 않음
    {"weights": {"overload": -1}},                    # 음수 가중치
    {"date": "2031-01-01"},                           # 예측 범위 밖
])
def test_optimize_api_rejects_bad_input(client, payload):
    body = {"date": _meta(client)["dates"]["max_date"], "hours": [8], **payload}
    r = client.post("/api/bus/optimize", json=body)
    assert r.status_code == 422, r.text


# ---------- 첫차·막차 시간대, 감차 조건 ----------

def test_service_minutes_counts_only_time_between_first_and_last_bus():
    from app.domains.bus.optimizer import service_minutes
    info = {"first_bus": "03:57", "last_bus": "22:10"}

    assert service_minutes(info, 3) == 3          # 03:57 ~ 03:59
    assert service_minutes(info, 4) == 60
    assert service_minutes(info, 22) == 11        # 22:00 ~ 22:10
    assert service_minutes(info, 23) == 0
    assert service_minutes({}, 8) == 60           # 첫차·막차 시각을 모르면 제한하지 않음
    assert service_minutes({"first_bus": "04:00", "last_bus": "00:30"}, 0) == 31   # 막차가 자정을 넘는 노선


def test_first_and_last_bus_hours_are_fixed_at_current_trips():
    from app.domains.bus.optimizer import trip_bounds
    info = {"first_bus": "03:57", "last_bus": "22:10"}

    assert trip_bounds(info, 3, 6.0, 14.0, current=1) == (1, 1, True)
    assert trip_bounds(info, 22, 6.0, 14.0, current=3) == (3, 3, True)
    assert trip_bounds(info, 8, 6.0, 14.0, current=8) == (5, 10, False)
    assert trip_bounds(info, 8, 6.0, 14.0, current=12) == (5, 12, False)   # 현행이 범위 밖이면 현행까지 넓힘


def _one_cell_inputs(onboard: float, current: int = 10, cut_floor: int | None = None) -> dict:
    cell = {"current": current, "low": 4, "high": 15, "onboard": onboard, "ratio": 1.0, "edge": False}
    if cut_floor is not None:
        cell["cut_floor"] = cut_floor
    trips = [0] * 24
    trips[8] = current
    return {"routes": {"r1": {"current": trips, "cells": {8: cell}, "fleet": 100, "fleet_estimated": False, "run_minutes": 60}}}


def test_cut_stops_at_cut_floor():
    """감차 허용 설정이라도 감차 하한 아래로는 줄이지 않음"""
    from app.domains.bus.optimizer import solve_cpsat
    weights = {"overload": 10, "trips": 1, "change": 0}
    onboard = 6 * 0.7 * 55            # 6회면 딱 목표 혼잡도 0.7

    free, _ = solve_cpsat(_one_cell_inputs(onboard), weights)
    floored, _ = solve_cpsat(_one_cell_inputs(onboard, cut_floor=7), weights)

    assert free["r1", 8] == 6         # 하한이 없으면 목표 혼잡도까지 줄임
    assert floored["r1", 8] == 7      # 줄인 뒤 혼잡도 0.6 이하가 되는 7회에서 멈춤


# ---------- 실행 이력 (P-2) ----------

def test_optimize_works_without_db_and_says_not_saved(client):
    # 준비: 테스트는 DB를 끈 상태 (conftest)
    body = {"date": _meta(client)["dates"]["max_date"], "hours": [8]}

    # 실행
    r = client.post("/api/bus/optimize", json=body)

    # 확인: 결과는 그대로, 저장만 안 됨
    assert r.status_code == 200, r.text
    out = r.json()
    assert out["db_saved"] is False and out["run_id"] is None
    assert out["plan"] and out["needs_review"] is True


def test_optimize_saves_requested_hours_when_db_is_on(client, monkeypatch):
    # 준비: 저장 함수를 가짜로 바꿔 무엇을 넘기는지 봄
    from app.db import repository as repo
    calls = []

    async def fake_save(domain, result, hours=None):
        calls.append((domain, result, hours))
        return 7

    monkeypatch.setattr(repo, "save_optimization_run", fake_save)
    body = {"date": _meta(client)["dates"]["max_date"], "hours": [9, 7, 8]}

    # 실행
    out = client.post("/api/bus/optimize", json=body).json()

    # 확인
    assert out["run_id"] == 7 and out["db_saved"] is True
    domain, result, hours = calls[0]
    assert domain == "bus" and hours == [7, 8, 9]          # 요청 스키마가 정렬함
    assert result["kpi"] == out["kpi"] and "run_id" not in result


def test_optimize_runs_empty_without_db(client):
    r = client.get("/api/bus/optimize/runs")
    assert r.status_code == 200, r.text
    assert r.json() == {"db": r.json()["db"], "items": []}
    assert r.json()["db"]["available"] is False


@pytest.mark.parametrize("limit", [0, 101])
def test_optimize_runs_rejects_bad_limit(client, limit):
    r = client.get("/api/bus/optimize/runs", params={"limit": limit})
    assert r.status_code == 422, r.text


def test_optimize_runs_says_503_when_db_drops(client, monkeypatch):
    # 서버가 뜬 뒤에 DB가 꺼지면 조회가 예외를 냄 → 500이 아니라 이유를 담은 503
    from app.db import repository as repo

    async def broken(domain, limit):
        raise ConnectionError("db down")

    monkeypatch.setattr(repo, "list_optimization_runs", broken)
    r = client.get("/api/bus/optimize/runs")
    assert r.status_code == 503 and "DB" in r.json()["detail"]


def test_adapter_methods_match_api(client):
    # 챗봇이 부르는 어댑터 메서드와 API가 같은 계산을 함 (park-next P-1)
    from app.core.registry import registry
    adapter = registry.get("bus")
    date = _meta(client)["dates"]["max_date"]
    route = _meta(client)["routes"][0]["route"]

    sim = {"route": route, "date": date, "hour": 8, "interval": 6}
    assert adapter.simulate(sim) == client.post("/api/bus/simulate", json=sim).json()

    opt = {"date": date, "hours": [7, 8]}
    direct, api = adapter.optimize(opt), client.post("/api/bus/optimize", json=opt).json()
    for key in ("plan", "kpi", "binding", "status"):
        assert direct[key] == api[key]


def test_same_optimization_run_is_not_saved_twice(monkeypatch):
    # 같은 조건·같은 결과를 연달아 저장하면 새 줄 없이 직전 id (PR #25 리뷰 LOW 4)
    import asyncio
    from app.db import repository as repo

    rows, added = [], []

    async def fake_list(domain, limit=20):
        return rows[-1:][::-1]

    async def fake_add(row):
        added.append(row)
        rows.append({"id": len(rows) + 1, "date": f"{row.target_date}", "hours": row.hours, "weights": row.weights,
                     "status": row.status, "overcrowded_before": row.overcrowded_before,
                     "overcrowded_after": row.overcrowded_after, "extra_trips": row.extra_trips})
        return len(rows)

    monkeypatch.setattr(repo, "list_optimization_runs", fake_list)
    monkeypatch.setattr(repo, "_add", fake_add)
    result = {"date": "2026-10-28", "weights": {"overload": 10, "trips": 1, "change": 0}, "status": "optimal",
              "kpi": {"overcrowded_before": 6, "overcrowded_after": 1, "extra_trips": 9}, "plan": []}

    first = asyncio.run(repo.save_optimization_run("bus", result, [8, 7]))
    again = asyncio.run(repo.save_optimization_run("bus", result, [7, 8]))
    other_hours = asyncio.run(repo.save_optimization_run("bus", result, [7, 8, 9]))
    other_weights = asyncio.run(repo.save_optimization_run("bus", {**result, "weights": {"overload": 10, "trips": 1, "change": 1}}, [7, 8, 9]))
    back = asyncio.run(repo.save_optimization_run("bus", result, [7, 8]))

    assert (first, again) == (1, 1) and len(added) == 3 + 1
    assert other_hours == 2 and other_weights == 3
    assert back == 4                                 # 바로 앞과 다르면 예전과 같아도 새 줄 (연속 실행만 건너뜀)
