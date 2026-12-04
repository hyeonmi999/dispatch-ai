"""기능 선택 일반화 채점기 (오정훈, 계획서 oh-evaluation.md Task E-3)

scripts/eval_router.py의 채점 규칙만 확인함 (LLM·실데이터 없이 돎).
"""
import pytest

from scripts.eval_router import ROUTER_SYSTEM, TOOLS, expected_label, keyword_label, llm_label, summarize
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
