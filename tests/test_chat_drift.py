"""챗봇에서 예측 오차 점검·재학습 권고 묻기 (오정훈, 계획서 oh-evaluation.md Task E-11, 요청 R-3의 챗봇 쪽)

챗봇은 박성훈의 점검 결과(eval/results/drift/*.json)를 읽어 문장으로 옮기기만 함. 판정을 다시 계산하지 않고,
재학습을 승인·반려하지도 않음 (결정은 화면에서 사람이).
"""
import datetime as dt
import json

import pytest

from app.config import DRIFT_RETRAIN_STEPS
from app.core import agent
from app.domains.bus import drift

NOW = dt.datetime(2026, 11, 19, 10, 0)


@pytest.fixture()
def bus(client):
    from app.core.registry import registry
    return registry.get("bus")


def _check(start, end, verdict="ok", ratio=1.004, coverage=88.2):
    """점검 결과 한 건 (drift.judge가 만드는 형식에서 챗봇이 읽는 필드)"""
    retrain = verdict == "retrain"
    return {
        "id": drift.check_id("replay", dt.date.fromisoformat(start), dt.date.fromisoformat(end)),
        "kind": "replay", "kind_label": "다시 돌려 봄", "window": {"start": start, "end": end, "days": 7},
        "model_version": "test", "reference_mae": 3.897,
        "metrics": {"rows": 100, "stop_hour_mae": round(3.897 * ratio, 3), "baseline_mae": 5.472,
                    "model_mae_on_baseline_rows": 3.926, "route_hour_cells": 10, "p90_coverage_pct": coverage, "mae_ratio": ratio},
        "checks": [], "verdict": verdict, "recommend": retrain,
        "reasons": ([f"정류장·시간 오차가 평가 때(3.90명)의 {ratio:.2f}배로, 기준 1.2배를 넘었습니다"] if retrain
                    else ["세 기준을 모두 통과했습니다. 지금 모델을 그대로 써도 됩니다."]),
        "next_steps": list(DRIFT_RETRAIN_STEPS) if retrain else [],
        "caution": drift.CAUTION["replay"], "needs_review": True,
    }


def _save(folder, *checks):
    for check in checks:
        (folder / f"{check['id']}.json").write_text(json.dumps(check, ensure_ascii=False), encoding="utf-8")


@pytest.mark.parametrize("message, has_route, expected", [
    ("재학습해야 해?", False, "drift"),
    ("이번 주 예측이 얼마나 빗나갔어?", False, "drift"),
    ("모델 점검 결과 알려줘", False, "drift"),
    ("지난주 예측 오차가 어땠어?", False, "drift"),
    # 다른 기능의 질문이 넘어오지 않는지 (고치기 전과 같은 의도)
    ("143번 내일 8시 예측해줘", True, "predict"),
    ("143번 내일 8시 증차해야 해?", True, "advise"),
    ("운행횟수를 늘리려면 어떤 절차가 필요해?", False, "ask"),
    ("오늘 저녁 뭐 먹을까?", False, None),
])
def test_drift_questions_are_told_apart(message, has_route, expected):
    assert agent.classify(message, has_route) == expected


def test_no_check_yet_says_so(client, bus, tmp_path, monkeypatch):
    monkeypatch.setattr(drift, "RESULTS_DIR", tmp_path)
    out = agent.run(bus, "재학습해야 해?", now=NOW)
    assert out["intent"] == "drift" and [t["name"] for t in out["tools"]] == ["drift"]
    assert "아직 예측 오차 점검 결과가 없습니다" in out["answer"]


def test_ok_week_reads_the_latest_check_and_does_not_decide(client, bus, tmp_path, monkeypatch):
    monkeypatch.setattr(drift, "RESULTS_DIR", tmp_path)
    _save(tmp_path, _check("2026-10-19", "2026-10-25"), _check("2026-10-26", "2026-11-01"))
    out = agent.run(bus, "이번 주 예측이 얼마나 빗나갔어?", now=NOW)
    answer = out["answer"]
    assert out["intent"] == "drift" and out["numbers_verified"] is True and out["needs_review"] is True
    assert answer.startswith("✅ 2026-10-26 ~ 2026-11-01 예측 점검(다시 돌려 봄) 결과는 '정상'입니다.")      # 가장 최근 주
    assert "3.91명" in answer and "평가 때(3.90명)의 1.00배" in answer and "88.2%" in answer
    assert "최근 점검 2번: 정상 2번" in answer
    assert "챗봇은 결정하지 않습니다" in answer and "모델 점검 패널" in answer


def test_retrain_week_gives_reasons_and_steps(client, bus, tmp_path, monkeypatch):
    # 실데이터에는 권고가 나온 주가 없어(5주 모두 정상) 만든 점검으로 확인
    monkeypatch.setattr(drift, "RESULTS_DIR", tmp_path)
    _save(tmp_path, _check("2026-10-19", "2026-10-25"), _check("2026-10-26", "2026-11-01", verdict="retrain", ratio=1.35, coverage=80.0))
    out = agent.run(bus, "재학습해야 해?", now=NOW)
    answer = out["answer"]
    assert out["numbers_verified"] is True
    assert "결과는 '재학습 권고'입니다" in answer and "기준 1.2배를 넘었습니다" in answer
    assert "python scripts/train_bus.py --mode real" in answer            # 다음에 할 일을 그대로 옮김
    assert "최근 점검 2번: 정상 1번 · 재학습 권고 1번" in answer
    assert "승인·보류·반려" in answer and "챗봇은 결정하지 않습니다" in answer


def test_chat_api_returns_drift_tool(client, tmp_path, monkeypatch):
    monkeypatch.setattr(drift, "RESULTS_DIR", tmp_path)
    _save(tmp_path, _check("2026-10-26", "2026-11-01"))
    body = client.post("/api/bus/chat", json={"message": "모델 점검 결과 알려줘"}).json()
    assert body["intent"] == "drift" and body["tools"][0]["name"] == "drift" and body["tools"][0]["ok"] is True
