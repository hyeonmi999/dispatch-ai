"""검색어 풀어 쓰기 (오정훈, 이슈 #83)

재현하는 문제: "증차하려면 어떤 절차가 필요해?"가 법령에 없는 낱말 '증차' 때문에 자동차대여사업 조항(시행규칙 제65조)과
서식 조각만 찾고, 사업계획 변경 조항(제31~33조)을 놓침. '증차'·'감차'를 법령 표현으로 풀어 **검색에만** 씀.
실제 색인으로 확인한 결과는 eval/results/rag_retrieval_83_before·after.json (40문항 검색은 고치기 전과 같음)
"""
import pytest
from langchain_core.embeddings import Embeddings

from app.core import rag


@pytest.fixture(scope="module", autouse=True)
def sample_model():
    """검색 검증에는 버스 예측 모델 학습이 필요하지 않습니다."""
    yield


def test_gloss_spells_out_field_words():
    assert rag.gloss_query("증차하려면 어떤 절차가 필요해?") == "증차(운행대수·운행횟수를 늘리는 사업계획 변경)하려면 어떤 절차가 필요해?"
    assert rag.gloss_query("143번 감차 기준") == "143번 감차(운행대수·운행횟수를 줄이는 사업계획 변경) 기준"
    assert rag.gloss_query("운행횟수를 늘리려면?") == "운행횟수를 늘리려면?"            # 해당 낱말이 없으면 그대로
    glossed = rag.gloss_query("증차")
    assert rag.gloss_query(glossed) == glossed                                         # 이미 풀어 쓴 것은 다시 붙이지 않음


class RecordingEmbeddings(Embeddings):
    """질문으로 어떤 글을 임베딩했는지 기록 (점수는 모두 같음)"""
    __test__ = False

    def __init__(self):
        self.queries = []

    def embed_documents(self, texts):
        return [[1.0, 0.0] for _ in texts]

    def embed_query(self, text):
        self.queries.append(text)
        return [1.0, 0.0]


def test_only_search_sees_the_gloss(tmp_path, monkeypatch):
    # 검색 질문만 풀어 쓰고, LLM에 넘기는 질문·응답의 question은 사용자가 쓴 그대로
    root = tmp_path / "bus"
    root.mkdir()
    (root / "law.txt").write_text("사업계획 변경 신고 절차", encoding="utf-8")
    embedder = RecordingEmbeddings()
    monkeypatch.setattr(rag, "VECTORSTORE_DIR", tmp_path / "index")
    monkeypatch.setattr(rag, "get_embedder", lambda _: embedder)
    prompts = []
    monkeypatch.setattr(rag.llm_module, "generate", lambda llm, system, user: prompts.append(user) or "신고합니다 [1]")

    result = rag.KnowledgeBase("bus", root).ask("증차하려면 어떤 절차가 필요해?", llm="qwen", embedding="bge")
    assert embedder.queries == ["증차(운행대수·운행횟수를 늘리는 사업계획 변경)하려면 어떤 절차가 필요해?"]
    assert prompts[0].endswith("[질문]\n증차하려면 어떤 절차가 필요해?")
    assert result["question"] == "증차하려면 어떤 절차가 필요해?"
