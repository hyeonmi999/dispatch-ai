# 노선 정보의 출발 시각별 한 바퀴 운행시간 (PR #45 후속, docs/plans/oh-assistant.md Task 10)
# 시간대별 운행시간 표(data/interim/runtime_table.parquet)는 커밋 제외라 합성 데이터에 없음 → 테스트에서 표를 직접 넣음.
# 표는 실제처럼 기준일(매주 일요일)마다 값이 달라서, 계획 날짜나 기준일을 잘못 고르면 값이 어긋남.
import datetime as dt
from types import SimpleNamespace

import pandas as pd
import pytest

from app.config import BUS_RUNTIME_LAG_DAYS, BUS_RUNTIME_WEEKS
from app.core import agent
from app.core.agent import _hourly_run, _short
from app.domains.bus.advisor import departures_by_hour
from app.domains.bus.features import daytype_of

TODAY = pd.Timestamp(dt.date.today())
PEAK_HOUR = 17          # 날짜·주 수(8) 같은 다른 근거 숫자와 겹치지 않는 시각 (답변 숫자 확인이 run_range를 실제로 쓰는지 보려고)


def _weekly_table(route: str, first: pd.Timestamp, last: pd.Timestamp, minutes_of) -> pd.DataFrame:
    """기준일(매주 일요일)마다 값이 다른 노선 하나의 평일 표. minutes_of(기준일 순번, 시각) → 분, None이면 칸 없음"""
    rows = [{"asof": asof, "route": route, "daytype": "weekday", "hour": h, "minutes": float(m), "days": 8}
            for i, asof in enumerate(pd.date_range(first, last, freq="W-SUN")) for h in range(24)
            if (m := minutes_of(i, h)) is not None]
    return pd.DataFrame(rows)


def _expected_plan_date(client) -> pd.Timestamp:
    """계획 날짜 규칙을 테스트에서 따로 계산: 오늘과 예측 범위 끝 중 이른 날부터 거슬러 올라간 가장 가까운 평일"""
    dates = client.get("/api/bus/meta").json()["dates"]
    day = min(TODAY, pd.Timestamp(dates["max_forecast_date"]))
    while daytype_of(day) != "weekday" or f"{day:%Y-%m-%d}" in set(dates["missing_dates"]):
        day -= pd.Timedelta(days=1)
    return day


def _departure_hours(adapter, route: str, date: pd.Timestamp) -> list[int]:
    """그날 계획에서 기점 출발이 있는 시각 (출발이 없는 시각은 시뮬레이션이 422)"""
    return [h for h, n in enumerate(departures_by_hour(adapter.advisor.analyze_day(route, date))) if n > 0]


def _usable_asof(table: pd.DataFrame, date: pd.Timestamp) -> pd.Timestamp:
    return table.loc[table["asof"] <= date - pd.Timedelta(days=BUS_RUNTIME_LAG_DAYS), "asof"].max()


@pytest.fixture
def bus(client, monkeypatch):
    from app.core.registry import registry
    adapter = registry.get("bus")

    def use(table):
        monkeypatch.setattr(adapter.dataset, "runtime_table", table)
        monkeypatch.setattr(adapter.dataset, "_run_profiles", {})
        adapter.advisor.clear_cache()

    yield adapter, use
    adapter.advisor.clear_cache()


@pytest.fixture
def table_case(client, bus):
    """매주 값이 오르는 표: 5~23시 고정값 + 5 + 순번, 16·18시 + 20, 17시 + 40 (0~4시는 칸 없음)"""
    adapter, use = bus
    route = adapter.dataset.routes[0]
    fixed = float(adapter.dataset.route_info_for(route, "weekday")["run_minutes"])
    plan = _expected_plan_date(client)

    def minutes_of(i, h):
        if h < 5:
            return None
        return fixed + i + (40 if h == PEAK_HOUR else 20 if abs(h - PEAK_HOUR) == 1 else 5)

    table = _weekly_table(route, plan - pd.Timedelta(days=150), TODAY, minutes_of)
    use(table)
    return adapter, route, fixed, plan, table


def _chat(client, route: str) -> dict:
    return client.post("/api/bus/chat", json={"message": f"{route}번 버스 노선 알려줘"}).json()


# ==================================================
# 1. API와 챗봇 답변
# ==================================================

def test_without_table_route_info_keeps_fixed_runtime_only(client, bus):
    """표가 없는 PC: run_by_hour는 null, 챗봇 답변은 예전과 같은 고정값 한 줄"""
    adapter, use = bus
    route = adapter.dataset.routes[0]
    fixed = float(adapter.dataset.route_info_for(route, "weekday")["run_minutes"])
    use(None)

    body = client.get(f"/api/bus/routes/{route}/info").json()
    out = _chat(client, route)

    assert body["run_by_hour"] is None and body["run_minutes"] == round(fixed)
    assert f"한 바퀴 약 {_short(body['run_minutes'])}분" in out["answer"]
    assert "노선 기본값" not in out["answer"] and "⏳" not in out["answer"]


def test_route_info_gives_hourly_runtime_of_plan_date(client, table_case):
    """계획 날짜와 그 날짜가 쓰는 기준일 표의 출발 시각별 값(실측 칸만)을 주고, 챗봇은 범위·가장 긴 시각을 한 줄 덧붙임"""
    adapter, route, fixed, plan, table = table_case
    asof = _usable_asof(table, plan)
    i = list(pd.date_range(table["asof"].min(), table["asof"].max(), freq="W-SUN")).index(asof)
    filled = [h for h in _departure_hours(adapter, route, plan) if h < 5]     # 표에 칸이 없는 0~4시 중 출발이 있는 시각
    assert filled, "합성 데이터의 0~4시에 출발이 있어야 '실측 없는 N시' 안내를 확인함"

    body = client.get(f"/api/bus/routes/{route}/info").json()
    out = _chat(client, route)

    run = body["run_by_hour"]
    assert run["date"] == f"{plan:%Y-%m-%d}" and run["asof"] == f"{asof:%Y-%m-%d}"
    assert run["daytype"] == "weekday" and run["weeks"] == BUS_RUNTIME_WEEKS
    assert len(run["minutes"]) == 24 and run["minutes"][:5] == [None] * 5      # 실측 없는 시각을 고정값으로 채우지 않음
    assert run["minutes"][PEAK_HOUR] == round(fixed + i + 40) and run["minutes"][12] == round(fixed + i + 5)
    assert run["filled_hours"] == filled                                        # 출발이 없는 시각(새벽)은 빠짐
    assert body["run_minutes"] == round(fixed)                                 # 고정값은 그대로 (meta와 같은 값)
    answer = out["answer"]
    assert f"한 바퀴 약 {_short(body['run_minutes'])}분 (노선 기본값)" in answer
    assert f"약 {round(fixed + i + 5)}~{round(fixed + i + 40)}분, 가장 긴 때 {PEAK_HOUR}시 출발" in answer
    assert (f"({plan:%m/%d} 계획에 쓰는 값 · {asof:%m/%d} 기준 최근 {BUS_RUNTIME_WEEKS}주 실측 중앙값, "
            f"실측 없는 {'·'.join(map(str, filled))}시는 노선 기본값)") in answer
    assert out["numbers_verified"] is True


def test_answer_numbers_are_backed_by_run_range(client, table_case):
    """가장 긴 시각 같은 새 숫자는 facts의 run_range가 근거 (PR 리뷰: 시각이 8이면 '8주'와 겹쳐 run_range 없이도 확인이 통과함)"""
    adapter, route, *_ = table_case

    _, answer, _, facts = agent._route_info(adapter, {"route": route})

    assert facts["run_range"]["peak_hour"] == PEAK_HOUR and f"가장 긴 때 {PEAK_HOUR}시 출발" in answer
    assert agent.verify_numbers(answer, facts) is True


def test_route_info_matches_simulation_and_optimization_on_plan_date(client, table_case):
    """같은 함수·같은 규칙이라, 계획 날짜로 시뮬레이션·최적화하면 그 시각 한 바퀴가 노선 정보와 같음"""
    adapter, route, fixed, plan, table = table_case
    run = client.get(f"/api/bus/routes/{route}/info").json()["run_by_hour"]
    hour = 8

    sim = client.post("/api/bus/simulate", json={"route": route, "date": run["date"], "hour": hour, "interval": 10})
    opt = client.post("/api/bus/optimize", json={"date": run["date"], "hours": [hour]})

    assert sim.status_code == 200 and opt.status_code == 200          # 계획 날짜는 시뮬레이션·최적화를 돌릴 수 있는 날
    runtime = sim.json()["fleet"]["runtime"]
    item = next(i for i in opt.json()["plan"] if i["route"] == route and i["hour"] == hour)
    assert runtime["source"] == "table" and runtime["asof"] == run["asof"] == opt.json()["runtime"]["asof"]
    assert run["minutes"][hour] == runtime["minutes"] == item["run_minutes"]
    # 이 표는 기준일마다 값이 달라, 4주 앞 날짜로 읽으면 다른 값 (계획 날짜를 잘못 고르면 이 테스트가 잡음)
    earlier = adapter.dataset.run_profile(route, "weekday", plan - pd.Timedelta(days=28), fixed)
    assert earlier.asof < pd.Timestamp(run["asof"]) and earlier.minutes[hour] != run["minutes"][hour]


def test_route_info_uses_today_when_inside_forecast_range(client, table_case, monkeypatch):
    """오늘이 예측 범위 안의 평일이면 계획 날짜는 오늘 (데이터를 새로 받은 뒤의 보통 경우, PR 리뷰).
    합성 데이터의 예측 범위는 지난 날짜라 어댑터의 '오늘'만 범위 안 평일로 바꿔 확인함"""
    import app.domains.bus.adapter as adapter_module
    adapter, route, fixed, plan, table = table_case
    missing = set(client.get("/api/bus/meta").json()["dates"]["missing_dates"])
    today = next(d for d in (plan - pd.Timedelta(days=k) for k in range(7, 30))
                 if daytype_of(d) == "weekday" and f"{d:%Y-%m-%d}" not in missing).date()

    class FakeDate(dt.date):
        @classmethod
        def today(cls):
            return today

    monkeypatch.setattr(adapter_module, "dt", SimpleNamespace(date=FakeDate, timedelta=dt.timedelta, datetime=dt.datetime))
    hour = 8

    run = client.get(f"/api/bus/routes/{route}/info").json()["run_by_hour"]
    sim = client.post("/api/bus/simulate", json={"route": route, "date": run["date"], "hour": hour, "interval": 10}).json()

    assert run["date"] == f"{today:%Y-%m-%d}" != f"{plan:%Y-%m-%d}"
    assert run["asof"] == f"{_usable_asof(table, pd.Timestamp(today)):%Y-%m-%d}" == sim["fleet"]["runtime"]["asof"]
    assert run["minutes"][hour] == sim["fleet"]["runtime"]["minutes"]


def test_route_info_ignores_table_newer_than_planning_rule(client, bus):
    """기준일이 계획 날짜 − 21일보다 늦은 표만 있으면 쓰지 않음 (3주 앞 계획이 그때 모르는 값을 쓰지 않는 규칙)"""
    adapter, use = bus
    route = adapter.dataset.routes[0]
    plan = _expected_plan_date(client)
    use(_weekly_table(route, plan - pd.Timedelta(days=BUS_RUNTIME_LAG_DAYS - 7), TODAY, lambda i, h: 200 + h))

    body = client.get(f"/api/bus/routes/{route}/info").json()

    assert body["run_by_hour"] is None
    assert "⏳" not in _chat(client, route)["answer"]


def test_flat_hourly_runtime_has_no_longest_hour(client, bus):
    """모든 실측 값이 같으면 범위·가장 긴 시각 없이 값 하나만. 실측 없는 시각은 노선 기본값이라고 밝힘 (PR 리뷰)"""
    adapter, use = bus
    route = adapter.dataset.routes[0]
    flat = round(float(adapter.dataset.route_info_for(route, "weekday")["run_minutes"])) + 30   # 노선 기본값과 다른 값
    plan = _expected_plan_date(client)
    use(_weekly_table(route, plan - pd.Timedelta(days=90), TODAY, lambda i, h: flat if 6 <= h <= 22 else None))

    filled = [h for h in _departure_hours(adapter, route, plan) if not 6 <= h <= 22]

    answer = _chat(client, route)["answer"]

    assert f"평일 출발 시각별 한 바퀴: 약 {flat}분 (" in answer and "가장 긴 때" not in answer
    assert f"실측 없는 {'·'.join(map(str, filled))}시는 노선 기본값)" in answer


def test_all_hours_measured_has_no_gap_note(client, bus):
    """24칸이 모두 실측이면 '실측 없는' 안내를 붙이지 않음"""
    adapter, use = bus
    route = adapter.dataset.routes[0]
    plan = _expected_plan_date(client)
    use(_weekly_table(route, plan - pd.Timedelta(days=90), TODAY, lambda i, h: 150 + h))

    answer = _chat(client, route)["answer"]

    assert "⏳" in answer and "실측 없는" not in answer


def test_hours_without_buses_are_not_counted_as_unmeasured(client, bus):
    """출발이 있는 시각이 모두 실측이면 새벽처럼 버스가 없는 시각이 비어도 안내를 붙이지 않음 (PR #61 리뷰 LOW 1)"""
    adapter, use = bus
    route = adapter.dataset.routes[0]
    plan = _expected_plan_date(client)
    departs = set(_departure_hours(adapter, route, plan))
    assert len(departs) < 24, "합성 데이터에 버스가 없는 시각이 있어야 이 경우를 확인함"
    use(_weekly_table(route, plan - pd.Timedelta(days=90), TODAY, lambda i, h: 150 + h if h in departs else None))

    run = client.get(f"/api/bus/routes/{route}/info").json()["run_by_hour"]
    answer = _chat(client, route)["answer"]

    assert run["filled_hours"] == [] and run["minutes"].count(None) == 24 - len(departs)
    assert "⏳" in answer and "실측 없는" not in answer


def test_unknown_departures_fall_back_to_general_note(client, table_case, monkeypatch):
    """그날 계획을 읽지 못해 출발 여부를 모르면 filled_hours는 null, 안내는 일반 문구"""
    adapter, route, *_ = table_case

    def no_plan(*args, **kwargs):
        raise ValueError("그날 계획 없음")

    monkeypatch.setattr(adapter.advisor, "analyze_day", no_plan)

    run = client.get(f"/api/bus/routes/{route}/info").json()["run_by_hour"]
    answer = _chat(client, route)["answer"]

    assert run["filled_hours"] is None and "실측 없는 시각은 노선 기본값)" in answer


def test_unexpected_error_is_not_hidden(client, table_case, monkeypatch):
    """그날 계획을 못 읽는 경우(ValueError)만 '모름'으로 보고, 다른 오류는 숨기지 않음 (PR #66 리뷰 LOW 2)"""
    adapter, route, *_ = table_case

    def broken(*args, **kwargs):
        raise KeyError("버그")

    monkeypatch.setattr(adapter.advisor, "analyze_day", broken)

    with pytest.raises(KeyError):
        client.get(f"/api/bus/routes/{route}/info")


def test_day_without_departures_gives_no_hourly_runtime(client, table_case, monkeypatch):
    """그날 계획에 이 노선 출발이 하나도 없으면(원천 집계 누락일 등) 그 값을 쓰는 계획이 없어 null (2026-12-04 리뷰)"""
    adapter, route, *_ = table_case
    empty_day = {"hourly": pd.DataFrame({"hour": range(24), "trips": [0.0] * 24})}
    monkeypatch.setattr(adapter.advisor, "analyze_day", lambda *args, **kwargs: empty_day)

    run = client.get(f"/api/bus/routes/{route}/info").json()["run_by_hour"]
    answer = _chat(client, route)["answer"]

    assert run is None and "⏳" not in answer


def test_chatbot_route_info_uses_conversation_now(client, table_case):
    """챗봇은 대화의 '지금'(agent.run now=…, 채점 --today)으로 계획 날짜를 고르고 API는 실제 오늘 (PR #61 리뷰 LOW 2)"""
    adapter, route, fixed, plan, table = table_case
    missing = set(client.get("/api/bus/meta").json()["dates"]["missing_dates"])
    then = next(d for d in (plan - pd.Timedelta(days=k) for k in range(7, 30))
                if daytype_of(d) == "weekday" and f"{d:%Y-%m-%d}" not in missing)

    out = agent.run(adapter, f"{route}번 버스 노선 알려줘", now=then.to_pydatetime().replace(hour=10))
    api = client.get(f"/api/bus/routes/{route}/info").json()["run_by_hour"]

    assert f"({then:%m/%d} 계획에 쓰는 값 · {_usable_asof(table, then):%m/%d} 기준" in out["answer"]
    assert api["date"] == f"{plan:%Y-%m-%d}"


def test_route_info_without_model_or_without_table_gives_no_hourly_runtime(client, bus, monkeypatch):
    """예측 모델이 없으면 계획을 돌릴 수 없어 null. 표가 없으면 계획 날짜(예측 범위 계산)를 구하지도 않음 (PR 리뷰)"""
    adapter, use = bus
    route = adapter.dataset.routes[0]
    plan = _expected_plan_date(client)
    use(_weekly_table(route, plan - pd.Timedelta(days=90), TODAY, lambda i, h: 150 + h))
    monkeypatch.setattr(adapter.forecaster, "ready", lambda: False)

    assert client.get(f"/api/bus/routes/{route}/info").json()["run_by_hour"] is None
    assert "⏳" not in _chat(client, route)["answer"]

    def no_plan_date(today):
        raise AssertionError("표가 없는데 계획 날짜(예측 범위 계산)를 구함")   # 앱 안에서 나도 테스트 클라이언트가 깨지지 않는 예외

    use(None)
    monkeypatch.setattr(adapter, "_plan_weekday", no_plan_date)
    assert client.get(f"/api/bus/routes/{route}/info").json()["run_by_hour"] is None


# ==================================================
# 2. 계획 날짜 (_plan_weekday)
# ==================================================

def test_plan_weekday_rule(client, bus):
    """범위 안의 평일이면 그날, 토요일·공휴일·달력에 없는 날이면 그 앞 평일, 범위 밖이면 범위 끝에서 거슬러 올라간 평일.
    범위 끝의 답과 갈리게 범위 끝보다 1주 넘게 앞선 날로 확인함 (PR 리뷰: 모두 범위 끝으로 모이면 '오늘' 분기를 못 봄)"""
    adapter, _ = bus
    dates = client.get("/api/bus/meta").json()["dates"]
    missing = set(dates["missing_dates"])
    first, last = pd.Timestamp(dates["min_date"]).date(), pd.Timestamp(dates["max_forecast_date"]).date()
    ok = lambda d: daytype_of(pd.Timestamp(d)) == "weekday" and f"{d:%Y-%m-%d}" not in missing   # noqa: E731
    days = [last - dt.timedelta(days=k) for k in range((last - first).days)]
    day_before = lambda d: d - dt.timedelta(days=1)                                                # noqa: E731
    weekday = next(d for d in days[7:] if ok(d))
    saturday = next(d for d in days[7:] if d.weekday() == 5 and ok(day_before(d)))
    holiday = next(d for d in days[7:] if d.weekday() < 5 and daytype_of(pd.Timestamp(d)) == "holiday" and ok(day_before(d)))
    absent = next((d for d in days if f"{d:%Y-%m-%d}" in missing and d.weekday() < 5 and ok(day_before(d))), None)

    assert adapter._plan_weekday(weekday) == weekday
    assert adapter._plan_weekday(saturday) == day_before(saturday)
    assert adapter._plan_weekday(holiday) == day_before(holiday)
    assert adapter._plan_weekday(last + dt.timedelta(days=30)) == next(d for d in days if ok(d))
    if absent is not None:                         # 합성 데이터에는 달력에 없는 평일이 있음 (2026-07-22)
        assert adapter._plan_weekday(absent) == day_before(absent)


def test_plan_weekday_gives_up_after_lookback(client, bus, monkeypatch):
    """거슬러 올라갈 날 수 안에 평일이 없으면 None → run_by_hour는 null (거짓 날짜를 대지 않음)"""
    import app.domains.bus.adapter as adapter_module
    adapter, use = bus
    route = adapter.dataset.routes[0]
    plan = _expected_plan_date(client)
    use(_weekly_table(route, plan - pd.Timedelta(days=90), TODAY, lambda i, h: 150 + h))
    monkeypatch.setattr(adapter_module, "ROUTE_INFO_PLAN_LOOKBACK_DAYS", 0)

    assert adapter._plan_weekday(plan.date()) is None
    assert client.get(f"/api/bus/routes/{route}/info").json()["run_by_hour"] is None


# ==================================================
# 3. 범위·가장 긴 시각 (_hourly_run)
# ==================================================

def test_hourly_run_uses_measured_hours_and_earliest_longest_hour():
    by_hour = {"date": "2026-11-20", "asof": "2026-10-25", "daytype": "weekday", "weeks": 8,
               "minutes": [None] * 6 + [200, 250, 250] + [210] * 15}

    assert _hourly_run(by_hour) == {"min": 200, "max": 250, "peak_hour": 7, "date": "11/20", "asof": "10/25", "weeks": 8,
                                    "filled_hours": None}
    assert _hourly_run({**by_hour, "filled_hours": [22]})["filled_hours"] == [22]
    assert _hourly_run(None) is None
    assert _hourly_run({**by_hour, "minutes": [None] * 24}) is None
