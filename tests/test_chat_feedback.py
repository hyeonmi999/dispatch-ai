"""챗봇 답변 평가 (오정훈, 계획서 oh-evaluation.md Task E-6)

답변 아래의 '도움이 됐어요 / 아니에요'를 chat_feedback 테이블에 남기고, '아니에요'가 눌린 질문을 다음 문제집의 후보로 뽑음.
테스트는 DB 없이 돌므로 저장 함수는 가짜로 바꿔 API의 동작(요청 형식·404·503)만 확인함.
"""
import pytest

from app.db import repository as repo
from scripts.export_chat_feedback import to_candidates


@pytest.fixture()
def saved(monkeypatch):
    """저장 함수를 가짜로 바꾸고, 불린 내용을 돌려줌 (대화 7번만 있다고 침)"""
    calls = []

    async def fake_save(domain, chat_id, helpful):
        calls.append((domain, chat_id, helpful))
        if chat_id != 7:
            return {"missing": True}
        return {"chat_id": chat_id, "helpful": helpful, "updated_at": "2026-12-01 21:00:00"}

    monkeypatch.setattr(repo, "save_chat_feedback", fake_save)
    return calls


def test_feedback_is_saved_and_can_be_changed(client, saved):
    body = client.post("/api/bus/chat/7/feedback", json={"helpful": True}).json()
    assert body == {"chat_id": 7, "helpful": True, "updated_at": "2026-12-01 21:00:00"}
    assert client.post("/api/bus/chat/7/feedback", json={"helpful": False}).json()["helpful"] is False   # 다시 누르면 바뀜
    assert saved == [("bus", 7, True), ("bus", 7, False)]


def test_feedback_for_unknown_chat_is_404(client, saved):
    res = client.post("/api/bus/chat/999/feedback", json={"helpful": True})
    assert res.status_code == 404 and res.json()["status"] and "대화 기록이 없습니다" in res.json()["detail"]


def test_feedback_request_must_say_helpful_or_not(client, saved):
    assert client.post("/api/bus/chat/7/feedback", json={}).status_code == 422
    assert client.post("/api/bus/chat/abc/feedback", json={"helpful": True}).status_code == 422
    assert saved == []


def test_feedback_without_db_is_503(client):
    # 테스트는 DB 없이 돎 → 남기지 못했다고 알림 (성공한 것처럼 답하지 않음)
    res = client.post("/api/bus/chat/7/feedback", json={"helpful": True})
    assert res.status_code == 503 and "DB에 연결할 수 없어" in res.json()["detail"]
    listing = client.get("/api/bus/chat/feedback", params={"helpful": "false"}).json()
    assert listing["items"] == [] and listing["db"]["available"] is False
    assert client.get("/api/bus/chat/feedback", params={"limit": 1000}).status_code == 422       # 목록 상한


def test_feedback_list_passes_filter(client, monkeypatch):
    seen = {}

    async def fake_list(domain, helpful=None, limit=20):
        seen.update(domain=domain, helpful=helpful, limit=limit)
        return [{"chat_id": 7, "helpful": False, "updated_at": "2026-12-01 21:00:00", "question": "강남역 가는 버스",
                 "answer": "제공된 규정 문서에서 근거를 찾을 수 없음", "intent": "ask", "tools": ["ask"], "numbers_verified": None}]

    monkeypatch.setattr(repo, "list_chat_feedback", fake_list)
    body = client.get("/api/bus/chat/feedback", params={"helpful": "false", "limit": 5}).json()
    assert seen == {"domain": "bus", "helpful": False, "limit": 5}
    assert body["items"][0]["question"] == "강남역 가는 버스" and body["items"][0]["tools"] == ["ask"]


def test_unhelpful_answers_become_question_candidates():
    rows = [
        {"chat_id": 9, "question": " 강남역 가는 버스 ", "answer": "근거를 찾을 수 없음", "intent": "ask", "tools": ["ask"],
         "updated_at": "2026-12-01 21:05:00"},
        {"chat_id": 8, "question": "강남역 가는 버스", "answer": "옛 답", "intent": "ask", "tools": ["ask"],
         "updated_at": "2026-12-01 21:00:00"},                                   # 같은 질문은 최근 것 하나만
        {"chat_id": 5, "question": "내일 비 와?", "answer": "범위 밖", "intent": "out_of_scope", "tools": [],
         "updated_at": "2026-12-01 20:00:00"},
    ]
    items = to_candidates(rows)
    assert [(i["id"], i["q"], i["expect_tools"]) for i in items] == [("C9", "강남역 가는 버스", ["ask"]), ("C5", "내일 비 와?", ["none"])]
    assert "맞는 기능으로 고친 뒤" in items[0]["note"] and items[0]["answer_then"] == "근거를 찾을 수 없음"
