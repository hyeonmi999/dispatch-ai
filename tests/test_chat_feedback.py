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


def test_double_click_updates_the_row_the_other_request_saved(monkeypatch):
    # 재현 (이슈 #75-2): 같은 답변을 동시에 두 번 누르면 두 요청이 모두 "줄 없음"을 보고 넣다가 chat_id 유일 제약에 걸림.
    # 예전엔 예외가 API까지 올라가 "DB에 연결할 수 없어"(503)로 안내함. 이제 먼저 들어간 줄을 고쳐 저장한 값을 돌려줌
    import asyncio
    import datetime as dt
    from types import SimpleNamespace

    from sqlalchemy.exc import IntegrityError

    from app.db import database as db

    other = SimpleNamespace(helpful=True, updated_at=dt.datetime(2026, 12, 12, 9, 0))     # 다른 요청이 먼저 넣은 줄
    steps = []

    class Rows:
        def __init__(self, row):
            self.row = row

        def scalars(self):
            return self

        def first(self):
            return self.row

        def one(self):
            assert self.row is not None
            return self.row

    class Session:
        def __init__(self):
            self.rolled_back = False

        async def __aenter__(self):
            return self

        async def __aexit__(self, *exc):
            return False

        async def get(self, model, key):
            return SimpleNamespace(id=key, domain="bus")

        async def execute(self, query):
            return Rows(other if self.rolled_back else None)     # 처음 읽을 때는 아직 없음

        def add(self, row):
            steps.append("add")

        async def commit(self):
            steps.append("commit")
            if not self.rolled_back:
                raise IntegrityError("INSERT chat_feedback", {}, Exception("Duplicate entry for key 'chat_id'"))

        async def rollback(self):
            steps.append("rollback")
            self.rolled_back = True

    monkeypatch.setitem(db.state, "available", True)
    monkeypatch.setattr(db, "SessionLocal", Session)
    saved = asyncio.run(repo.save_chat_feedback("bus", 7, False))
    assert steps == ["add", "commit", "rollback", "commit"]
    assert saved["chat_id"] == 7 and saved["helpful"] is False and other.helpful is False
