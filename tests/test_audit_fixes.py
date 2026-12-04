"""2026-12-04 전체 서비스 점검에서 나온 박성훈 몫 (b안 1~7) 재현 테스트"""
import datetime as dt
import re

import pytest

from app.domains.bus.advisor import fmt_congestion


def meta(client):
    return client.get("/api/bus/meta").json()


# 1. 권고 이력 목록의 limit: 음수면 500, 상한이 없어 limit=100000이면 전부 돌려줬음
@pytest.mark.parametrize("path", ["/api/advisories", "/api/advisories/batches"])
@pytest.mark.parametrize("limit", [-1, 0, 101])
def test_history_limit_is_bounded(client, path, limit):
    r = client.get(path, params={"limit": limit})
    assert r.status_code == 422, r.text
    assert r.json()["status"] == "validation_error"


@pytest.mark.parametrize("path", ["/api/advisories", "/api/advisories/batches"])
def test_history_limit_default_and_max_ok(client, path):
    assert client.get(path).status_code == 200
    assert client.get(path, params={"limit": 100}).status_code == 200


# 2. /advise에 틀린 llm·embedding 값을 넣으면 500이었음
@pytest.mark.parametrize("bad", [{"llm": "nope"}, {"embedding": "nope"}])
def test_advise_bad_llm_option_is_422(client, bad):
    m = meta(client)
    body = {"route": m["routes"][0]["route"], "date": m["dates"]["max_date"], "hour": 8, "use_llm": False, **bad}
    r = client.post("/api/bus/advise", json=body)
    assert r.status_code == 422, r.text
    assert r.json()["status"] == "validation_error"


# 3. /overview는 예측 범위 밖이면 200 + 빈 목록이었음 (다른 API는 422)
def test_overview_out_of_range_is_422(client):
    m = meta(client)
    far = dt.date.fromisoformat(m["dates"]["max_date"]) + dt.timedelta(days=60)
    r = client.get("/api/bus/overview", params={"date": f"{far}", "hour": 8})
    assert r.status_code == 422, r.text
    assert "모든 노선" in r.json()["detail"]


def test_overview_in_range_still_lists_routes(client):
    m = meta(client)
    body = client.get("/api/bus/overview", params={"date": m["dates"]["max_date"], "hour": 8}).json()
    assert {r["route"] for r in body["routes"]} == {r["route"] for r in m["routes"]}


# 4. 같은 카드에서 화면은 0.99(버림), 판단 근거는 "1.00 (혼잡)"(반올림)이었음
@pytest.mark.parametrize("value, text", [(0.995, "0.99"), (0.798, "0.79"), (0.8, "0.80"), (1.0, "1.00"), (0.29, "0.29")])
def test_fmt_congestion_floors_like_screen(value, text):
    assert fmt_congestion(value) == text


def test_advise_rationale_uses_same_congestion_text(client):
    m = meta(client)
    a = client.post("/api/bus/advise", json={"route": m["routes"][0]["route"], "date": m["dates"]["max_date"],
                                             "hour": 8, "use_llm": False}).json()
    line = next(x for x in a["rationale"] if "최대 혼잡 구간" in x)
    shown = float(re.search(r"혼잡도 (\d\.\d\d) \(", line).group(1))
    ratio = a["congestion"]["ratio"]                      # 소수 셋째 자리 반올림 값
    assert shown <= ratio + 0.0005 and ratio - shown < 0.0105   # 버림이라 올라가지 않음


# 7. '배차 현황'은 노선 기본정보 고정값(230분)을, 시뮬레이션·최적화는 시각별 표(243분)를 보여 숫자가 달랐음
def test_timeseries_hours_carry_same_runtime_as_simulator(client):
    m = meta(client)
    route, date = m["routes"][0]["route"], m["dates"]["max_date"]
    hours = client.get(f"/api/bus/routes/{route}/timeseries", params={"date": date}).json()["hours"]
    assert all({"minutes", "source", "fixed_minutes"} <= set(h["run"]) for h in hours)
    sim = client.post("/api/bus/simulate", json={"route": route, "date": date, "hour": 8, "interval": 6}).json()
    h8 = next(h for h in hours if h["hour"] == 8)
    assert h8["run"]["minutes"] == sim["fleet"]["runtime"]["minutes"]
    assert h8["run"]["source"] == sim["fleet"]["runtime"]["source"]
