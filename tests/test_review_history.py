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
