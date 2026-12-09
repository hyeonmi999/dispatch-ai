"""지난 검토 이력 → 다음 권고 (app/domains/bus/review_history.py, 제출 점검표 #9)"""
import pandas as pd

from app.domains.bus import review_history as rh


def _item(i, date, action, status, note=""):
    return {"id": i, "date": date, "hour": 8, "action": action, "review_status": status, "reviewer_note": note,
            "congestion": 0.9, "current_interval": 6.0, "recommended_interval": 5.0, "reviewer": "", "reviewed_at": None}


ACTUAL = {"2026-10-07": 0.95, "2026-10-14": 0.6, "2026-10-21": None, "2026-10-28": 1.1}


def test_counts_hindsight_and_reason():
    items = [
        _item(4, "2026-10-28", "increase", "rejected", "기사 수급 어려움"),
        _item(3, "2026-10-21", "increase_limited", "held"),
        _item(2, "2026-10-14", "increase", "approved"),
        _item(1, "2026-10-07", "keep", "approved"),
    ]
    out = rh.summarize("increase", items, lambda d, h: ACTUAL[d])
    assert out["n"] == 4 and out["counts"] == {"approved": 2, "held": 1, "rejected": 1}
    # 증차와 '인가대수 한계'는 같은 묶음
    assert out["same_action"] == {"action": "increase", "n": 3, "counts": {"approved": 1, "held": 1, "rejected": 1}}
    # 실측이 있는 증차 권고 2건: 반려했는데 붐빈 날 1(10/28), 승인했는데 안 붐빈 날 1(10/14). 10/21은 실측 전
    assert out["hindsight"] == {"increase_with_actual": 2, "declined_but_crowded": 1, "approved_not_crowded": 1}
    assert any("실제로 과밀" in n for n in out["notes"])
    assert out["notes"][-1] == "최근 사유 (2026-10-28 반려): 기사 수급 어려움"
    assert out["items"][1]["actual_congestion"] is None and out["items"][0]["actual_crowded"] is True


def test_empty_history_has_no_notes():
    out = rh.summarize("keep", [], lambda d, h: None)
    assert out["n"] == 0 and out["notes"] == [] and out["items"] == []


def test_same_date_counts_once_latest_review_wins():
    """같은 날 권고를 두 번 만들어 검토했으면 최근 검토(앞쪽) 하나만 셈"""
    items = [_item(2, "2026-10-07", "increase", "rejected", "재검토 뒤 반려"), _item(1, "2026-10-07", "increase", "approved")]
    out = rh.summarize("increase", items, lambda d, h: 0.9)
    assert out["n"] == 1 and out["counts"]["rejected"] == 1 and out["counts"]["approved"] == 0
    assert out["hindsight"]["declined_but_crowded"] == 1


def test_items_are_capped():
    items = [_item(i, f"2026-10-{i + 1:02d}", "increase", "approved") for i in range(rh.SHOW_ITEMS + 3)]
    assert len(rh.summarize("increase", items, lambda d, h: 0.9)["items"]) == rh.SHOW_ITEMS


def test_adapter_keeps_same_daytype_and_attaches_actual(client):
    """버스 어댑터: 다른 요일유형은 빼고, 실측이 있는 날은 실제 최대 혼잡도를 붙임 (DB 없이 이력만 넣어 확인)"""
    from app.core.registry import registry
    from app.domains.bus.features import daytype_of

    bus = registry.get("bus")
    meta = client.get("/api/bus/meta").json()
    route = meta["routes"][0]["route"]
    dates = pd.date_range(meta["dates"]["min_date"], meta["dates"]["max_date"])
    weekdays = [d for d in dates if daytype_of(d) == "weekday"]
    weekend = next(d for d in dates if daytype_of(d) != "weekday")
    advice = client.post("/api/bus/advise", json={"route": route, "date": f"{weekdays[-1]:%Y-%m-%d}", "hour": 8,
                                                  "use_llm": False}).json()
    assert advice["past_reviews"] is None                       # 테스트는 DB를 끔 → 이력 없음
    items = [_item(1, f"{weekdays[0]:%Y-%m-%d}", "increase", "rejected"), _item(2, f"{weekend:%Y-%m-%d}", "increase", "approved")]
    out = bus.review_history(advice, items)
    assert out["n"] == 1 and out["items"][0]["id"] == 1
    assert out["items"][0]["actual_congestion"] is not None
    # 권고 날짜보다 뒤의 검토는 "지난 이력"이 아님 → 남는 것이 없으면 None
    earlier = client.post("/api/bus/advise", json={"route": route, "date": f"{weekdays[0]:%Y-%m-%d}", "hour": 8,
                                                   "use_llm": False}).json()
    later = [_item(3, f"{weekdays[-1]:%Y-%m-%d}", "increase", "rejected")]
    assert bus.review_history(earlier, later) is None


def test_adapter_filters_daytype_before_cutting(client):
    """요일유형으로 먼저 거르고 나서 PAST_REVIEW_LIMIT건으로 자름 (#62 리뷰 LOW 1)

    최근 평일 검토가 20건 넘게 쌓여도 주말 권고에는 예전 주말 검토가 남아야 함. 남은 같은 요일유형 이력은 20건까지만 씀.
    """
    from app.config import PAST_REVIEW_LIMIT
    from app.core.registry import registry
    from app.domains.bus.features import daytype_of

    bus = registry.get("bus")
    meta = client.get("/api/bus/meta").json()
    route = meta["routes"][0]["route"]
    end = pd.Timestamp(meta["dates"]["max_date"])
    weekend = next(d for d in pd.date_range(end=end, periods=14)[::-1] if daytype_of(d) != "weekday")
    advice = client.post("/api/bus/advise", json={"route": route, "date": f"{weekend:%Y-%m-%d}", "hour": 8,
                                                  "use_llm": False}).json()
    # 최근 검토부터: 권고 날짜 이전 평일 검토 PAST_REVIEW_LIMIT + 5건이 앞에, 같은 요일유형 주말 검토 1건이 맨 뒤
    old_days = pd.date_range(end=weekend - pd.Timedelta(days=1), periods=60)[::-1]
    weekdays = [d for d in old_days if daytype_of(d) == "weekday"][:PAST_REVIEW_LIMIT + 5]
    same_type = next(d for d in old_days if daytype_of(d) == daytype_of(weekend))
    items = [_item(100 + i, f"{d:%Y-%m-%d}", "increase", "approved") for i, d in enumerate(weekdays)]
    items.append(_item(1, f"{same_type:%Y-%m-%d}", "increase", "rejected", "주말 사유"))
    out = bus.review_history(advice, items)
    assert out is not None and out["n"] == 1 and out["items"][0]["id"] == 1

    # 같은 요일유형 이력이 PAST_REVIEW_LIMIT보다 많으면 최근 것부터 그 수까지만 (실측 조회도 그만큼만)
    wd_end = next(d for d in pd.date_range(end=end, periods=7)[::-1] if daytype_of(d) == "weekday")
    wd_advice = client.post("/api/bus/advise", json={"route": route, "date": f"{wd_end:%Y-%m-%d}", "hour": 8,
                                                     "use_llm": False}).json()
    many = [d for d in pd.date_range(end=wd_end, periods=60)[::-1] if daytype_of(d) == "weekday"][:PAST_REVIEW_LIMIT + 5]
    calls = []
    real = bus.advisor.hour_state

    def counting(route_, date, hour):
        calls.append(date)
        return real(route_, date, hour)

    bus.advisor.hour_state = counting
    try:
        out = bus.review_history(wd_advice, [_item(i, f"{d:%Y-%m-%d}", "keep", "approved") for i, d in enumerate(many)])
    finally:
        del bus.advisor.hour_state
    assert out["n"] == PAST_REVIEW_LIMIT and len(calls) == PAST_REVIEW_LIMIT


def test_past_reviews_query_filters_until_date_and_reads_enough(monkeypatch):
    """DB 쿼리: 권고 날짜까지만, 그리고 20건이 아니라 넉넉히(LIST_LIMIT_MAX) 읽음 (#62 리뷰 LOW 1)"""
    import asyncio

    from app.config import LIST_LIMIT_MAX
    from app.db import database as db
    from app.db import repository as repo

    seen = []

    class FakeResult:
        def scalars(self):
            return self

        def all(self):
            return []

    class FakeSession:
        async def __aenter__(self):
            return self

        async def __aexit__(self, *a):
            return False

        async def execute(self, q):
            seen.append(q)
            return FakeResult()

    monkeypatch.setitem(db.state, "available", True)
    monkeypatch.setattr(db, "SessionLocal", lambda: FakeSession(), raising=False)
    assert asyncio.run(repo.past_reviews("bus", "143", 8, until="2026-10-28")) == []
    sql = str(seen[0].compile(compile_kwargs={"literal_binds": True}))
    assert "target_date <= '2026-10-28'" in sql
    assert f"LIMIT {LIST_LIMIT_MAX}" in sql
    asyncio.run(repo.past_reviews("bus", "143", 8))                 # until 없으면 날짜 조건 없음
    assert "target_date" not in str(seen[1].compile(compile_kwargs={"literal_binds": True})).split("WHERE")[1]


def test_review_history_failure_does_not_block_advise(client, monkeypatch, caplog):
    """이력 정리에서 예상 못 한 예외가 나도 /advise는 200, past_reviews는 null, 경고는 남김 (#62 리뷰 LOW 2)"""
    from app.core import history
    from app.core.registry import registry

    bus = registry.get("bus")
    meta = client.get("/api/bus/meta").json()
    route, date = meta["routes"][0]["route"], meta["dates"]["max_date"]
    asked = {}

    async def fake_past_reviews(domain, target, hour, until=None, limit=100):
        asked.update(domain=domain, target=target, hour=hour, until=until)
        return [_item(1, date, "increase", "rejected")]

    def broken(advice, items):
        raise RuntimeError("정리 실패")

    monkeypatch.setattr(history.repo, "past_reviews", fake_past_reviews)
    monkeypatch.setattr(bus, "review_history", broken)
    with caplog.at_level("WARNING", logger="app.core.history"):
        r = client.post("/api/bus/advise", json={"route": route, "date": date, "hour": 8, "use_llm": False})
    assert r.status_code == 200 and r.json()["past_reviews"] is None
    assert asked == {"domain": "bus", "target": route, "hour": 8, "until": date}     # 권고 날짜까지만 읽게 넘김
    assert any("지난 검토 이력을 정리하지 못해" in m for m in caplog.messages)
