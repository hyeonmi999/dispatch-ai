"""기능 선택 일반화 채점기 (오정훈, 계획서 oh-evaluation.md Task E-3)

scripts/eval_router.py의 채점 규칙만 확인함 (LLM·실데이터 없이 돎).
"""
import pytest

from scripts.eval_router import (
    NEGATIVE_FILE, ROUTER_SYSTEM, TOOLS, expected_label, keyword_label, llm_label, load_negatives, picked_label, slots_ok, summarize,
    summarize_negatives,
)
from app.core import agent


@pytest.fixture(scope="module", autouse=True)
def sample_model():
    """채점 규칙만 확인하므로 버스 예측 모델 학습이 필요하지 않습니다."""
    yield


def test_expected_label_per_item_kind():
    assert expected_label({"expect_tools": ["guide"]}) == "guide"
    assert expected_label({"expect_tools": ["none"]}) == "none"                 # 범위 밖
    assert expected_label({"tools": [], "intent": "clarify"}) is None           # 되묻기는 기능 선택을 채점하지 않음


def test_keyword_label_reads_the_service_response():
    assert keyword_label({"tools": [{"name": "advise", "ok": False}], "intent": "advise"}) == "advise"     # 기능이 오류를 내도 고른 기능
    assert keyword_label({"tools": [], "intent": "out_of_scope"}) == "none"
    assert keyword_label({"tools": [], "intent": "clarify"}) == "clarify"


@pytest.mark.parametrize("text, expected", [
    ("guide", "guide"), (" Predict\n", "predict"), ("`route_info`", "route_info"), ("기능: advise.", "advise"),
    ("길안내", "invalid"), ("", "invalid"), ("I think it is about buses", "invalid"),
])
def test_llm_label(text, expected):
    assert llm_label(text) == expected


def test_router_prompt_lists_every_service_tool():
    assert set(TOOLS) - {"none"} == set(agent.HANDLERS)        # 서비스에 기능을 더하면 분류 목록에도 더해야 함
    assert all(name in ROUTER_SYSTEM for name in TOOLS)


def test_summary_counts_what_was_lost_on_paraphrase():
    rows = [
        {"base_id": "A", "variant": "original", "expected": "guide", "keyword": "guide"},
        {"base_id": "A", "variant": "paraphrase", "expected": "guide", "keyword": "guide"},
        {"base_id": "A", "variant": "paraphrase", "expected": "guide", "keyword": "ask"},        # 원래는 맞혔는데 놓침
        {"base_id": "B", "variant": "original", "expected": "predict", "keyword": "advise"},
        {"base_id": "B", "variant": "paraphrase", "expected": "predict", "keyword": "advise"},   # 원래도 틀림 → 놓친 것으로 세지 않음
    ]
    s = summarize(rows, "keyword")
    assert s["original"] == {"n": 2, "correct": 1, "accuracy": 0.5}
    assert s["paraphrase"] == {"n": 3, "correct": 1, "accuracy": 0.333}
    assert s["lost_on_paraphrase"] == 1


def test_ambiguous_items_are_scored_separately_and_original_score_is_kept():
    """PR #52 리뷰: 뜻이 모호한 문항은 점수를 고쳐 쓰지 않고, 뺀 점수와 이유·새 분모를 따로 냄"""
    rows = [
        {"id": "A", "base_id": "A", "variant": "original", "expected": "simulate", "keyword": "simulate"},
        {"id": "A-p1", "base_id": "A", "variant": "paraphrase", "no": 1, "expected": "simulate", "keyword": "simulate"},
        {"id": "A-p2", "base_id": "A", "variant": "paraphrase", "no": 2, "expected": "simulate", "keyword": "advise"},
    ]
    s = summarize(rows, "keyword", {"A-p2": "4분으로인지 4분만큼인지 모호"})
    assert s["paraphrase"] == {"n": 2, "correct": 1, "accuracy": 0.5}                       # 원래 점수는 그대로
    assert s["paraphrase_without_ambiguous"] == {"n": 1, "correct": 1, "accuracy": 1.0, "excluded": {"A-p2": "4분으로인지 4분만큼인지 모호"}}
    assert "paraphrase_without_ambiguous" not in summarize(rows, "keyword")                 # 표시한 문항이 없으면 내지 않음


def test_slots_are_checked_apart_from_the_function():
    item = {"slots": {"route": "143", "hour": 8}}
    assert slots_ok(item, {"slots": {"route": "143", "hour": 8, "date": "2026-10-28"}}) is True
    assert slots_ok(item, {"slots": {"route": "143", "hour": 18}}) is False                 # 기능은 맞혀도 시간을 다르게 읽음
    assert slots_ok({"q": "값을 적어 두지 않은 문항"}, {"slots": {}}) is None
    rows = [
        {"id": "A-p1", "base_id": "A", "variant": "paraphrase", "no": 1, "expected": "predict", "keyword": "predict", "keyword_slots_ok": True},
        {"id": "A-p2", "base_id": "A", "variant": "paraphrase", "no": 2, "expected": "predict", "keyword": "predict", "keyword_slots_ok": False},
        {"id": "B-p1", "base_id": "B", "variant": "paraphrase", "no": 1, "expected": "ask", "keyword": "ask", "keyword_slots_ok": None},
    ]
    s = summarize(rows, "keyword")
    assert s["paraphrase"]["correct"] == 3 and s["paraphrase_with_slots"] == {"n": 2, "correct": 1, "accuracy": 0.5}


# ==================================================
# 음성 문항 (PR #53 리뷰: 넓힌 낱말이 다른 기능의 질문을 가로채는지)
# ==================================================

def test_picked_label_counts_asking_back_by_the_chosen_function():
    """값이 빠져 되물어도 어느 기능으로 갔는지가 오탐의 기준"""
    assert picked_label({"tools": [{"name": "advise", "ok": True}], "intent": "advise"}, None) == "advise"
    assert picked_label({"tools": [], "intent": "clarify"}, "simulate") == "simulate"
    assert picked_label({"tools": [], "intent": "clarify"}, None) == "clarify"
    assert picked_label({"tools": [], "intent": "out_of_scope"}, None) == "none"


def test_negative_file_format():
    items, sha = load_negatives(NEGATIVE_FILE)
    allowed = set(agent.HANDLERS) | {"none"}
    assert len(sha) == 64 and len({i["id"] for i in items}) == len(items)
    assert all(i["expect"] in allowed and i["trigger_intent"] in allowed for i in items)
    assert {i["polarity"] for i in items} == {"negative", "positive"}
    # 음성 문항은 문장에 든 낱말의 기능이 정답이 아니고, 대조군은 그 기능이 정답
    assert all((i["expect"] != i["trigger_intent"]) == (i["polarity"] == "negative") for i in items)
    assert all(i["trigger_word"] in i["q"] for i in items)


def test_negative_summary_counts_false_positives_to_the_trigger():
    rows = [
        {"id": "N1", "polarity": "negative", "expected": "predict", "trigger_intent": "simulate", "keyword": "simulate"},     # 낱말에 끌려감
        {"id": "N2", "polarity": "negative", "expected": "none", "trigger_intent": "guide", "keyword": "ask"},               # 틀렸지만 낱말 탓은 아님
        {"id": "N3", "polarity": "negative", "expected": "route_info", "trigger_intent": "advise", "keyword": "route_info"},
        {"id": "P1", "polarity": "positive", "expected": "advise", "trigger_intent": "advise", "keyword": "advise"},
    ]
    s = summarize_negatives(rows, "keyword")
    assert s["negative"] == {"n": 3, "correct": 1, "accuracy": 0.333, "to_trigger": 1}
    assert s["positive"] == {"n": 1, "correct": 1, "accuracy": 1.0}
    assert s["wrong"] == {"N1": "predict → simulate", "N2": "none → ask"}
