# ==================================================
# 공통 API 라우터 (도메인 무관)
# ==================================================
# 도메인은 경로 파라미터로 구분하고, 처리는 레지스트리에 등록된 어댑터에 위임합니다.
#
#   GET  /api/domains                  등록된 도메인 목록·상태
#   GET  /api/{domain}/schema          도메인별 요청 스키마
#   POST /api/{domain}/predict         수요 예측
#   POST /api/{domain}/ask             규정 질의응답 (RAG)
#   POST /api/{domain}/advise          배차 권고 (예측 + 규정 근거, needs_review)
#   POST /api/{domain}/chat            배차 상담 챗봇 (질문 → 맞는 기능 호출 → 답변)
#   GET  /api/advisories               권고 이력 (MariaDB, 개별)
#   GET  /api/advisories/batches       권고 이력 (시간대별 전체 노선 묶음)
#   POST /api/advisories/{id}/review   담당자 검토 결과 기록

from fastapi import APIRouter, Body, HTTPException, Query
from fastapi.concurrency import run_in_threadpool
from pydantic import ValidationError

from app.config import LIST_LIMIT_MAX
from app.core import agent
from app.core.domain import DomainAdapter, DomainNotImplemented
from app.core.history import past_reviews_for
from app.core.llm import llm_status
from app.core.registry import registry
from app.core.schemas import REVIEW_LABELS, AskRequest, ChatRequest, ChatResponse, EmbeddingChoice, LLMOptions, ReviewRequest
from app.db import database as db
from app.db import repository as repo

router = APIRouter(prefix="/api")


def get_domain(name: str) -> DomainAdapter:
    adapter = registry.get(name)
    if adapter is None:
        names = ", ".join(a.name for a in registry.all())
        raise HTTPException(404, f"등록되지 않은 도메인입니다: {name} (등록: {names})")
    return adapter


def validation_error(e: ValidationError) -> HTTPException:
    return HTTPException(422, e.errors(include_url=False, include_context=False))


# ==================================================
# 1. 상태
# ==================================================

@router.get("/health", tags=["상태"])
def health():
    return {
        "status": "ok",
        "llm": llm_status(),
        "db": db.state,
        "domains": [a.info() for a in registry.all()],
    }


@router.get("/domains", tags=["상태"])
def domains():
    return [a.info() for a in registry.all()]


@router.get("/{domain}/schema", tags=["공통"])
def schema(domain: str):
    adapter = get_domain(domain)
    return {**adapter.info(), "schemas": adapter.schemas()}


# ==================================================
# 2. 예측
# ==================================================

@router.post("/{domain}/predict", tags=["공통"], summary="수요 예측")
async def predict(domain: str, payload: dict = Body(..., examples=[{"route": "143", "date": "2026-10-14", "hour": 8}])):
    adapter = get_domain(domain)
    try:
        result = await run_in_threadpool(adapter.predict, payload)
    except ValidationError as e:
        raise validation_error(e)
    saved_id = await repo.save_prediction(domain, result)
    return {**result, "db_saved": saved_id is not None, "prediction_id": saved_id}


# ==================================================
# 3. 규정 질의응답 (RAG)
# ==================================================

@router.get("/{domain}/knowledge-status", response_model=dict[str, bool], tags=["상태"],
            summary="문서 검색 색인 갱신 필요 여부")
def knowledge_status(domain: str, embedding: EmbeddingChoice = "bge"):
    knowledge = get_domain(domain).knowledge_base
    return {"rebuild_required": knowledge.has_docs() and knowledge.index_needs_rebuild(embedding)}


@router.post("/{domain}/ask", tags=["공통"], summary="규정 질의응답 (근거 문서·조항 포함)")
async def ask(domain: str, req: AskRequest):
    adapter = get_domain(domain)
    if not adapter.implemented and not adapter.knowledge_base.has_docs():
        raise DomainNotImplemented(domain, "ask")
    result = await run_in_threadpool(
        adapter.knowledge_base.ask, req.question, req.llm, req.embedding, req.top_k, req.use_llm, role=req.role,
    )
    saved_id = await repo.save_qa(domain, result)
    return {**result, "domain": domain, "db_saved": saved_id is not None}


# ==================================================
# 4. 배차 권고
# ==================================================

@router.post("/{domain}/advise", tags=["공통"], summary="배차 권고 (needs_review)")
async def advise(domain: str, payload: dict = Body(..., examples=[{"route": "143", "date": "2026-10-14", "hour": 8, "llm": "qwen", "embedding": "bge", "use_llm": True}])):
    adapter = get_domain(domain)
    try:
        # llm·embedding 값이 틀리면 500이 아니라 다른 입력 오류와 같이 422
        options = LLMOptions(**{k: payload.pop(k) for k in ("llm", "embedding", "use_llm") if k in payload})
        result = await run_in_threadpool(adapter.advise, payload, options.llm, options.embedding, options.use_llm)
    except ValidationError as e:
        raise validation_error(e)
    # 같은 대상·시간대의 지난 검토 이력을 붙여 저장 (담당자가 그때 무엇을 보고 판단했는지 남음, 점검표 #9)
    result["past_reviews"] = await past_reviews_for(adapter, domain, result)
    advisory_id = await repo.save_advisory(domain, result, options.llm)
    return {**result, "advisory_id": advisory_id, "db_saved": advisory_id is not None}


# ==================================================
# 5. 배차 상담 챗봇
# ==================================================

@router.post("/{domain}/chat", response_model=ChatResponse, tags=["공통"], summary="배차 상담 챗봇 (needs_review)")
async def chat(domain: str, req: ChatRequest):
    adapter = get_domain(domain)
    if not adapter.implemented:
        raise DomainNotImplemented(domain, "chat")
    history = [turn.model_dump() for turn in req.history]
    location = req.location.model_dump() if req.location else None
    result = await run_in_threadpool(
        agent.run, adapter, req.message, history, req.llm, req.embedding, req.use_llm, location, role=req.role)
    chat_id = await repo.save_chat(domain, req.message, result)
    return {**result, "domain": domain, "chat_id": chat_id, "db_saved": chat_id is not None}


# ==================================================
# 6. 권고 이력 / 담당자 검토
# ==================================================

@router.get("/advisories", tags=["이력"])
async def advisories(domain: str | None = None, limit: int = Query(20, ge=1, le=LIST_LIMIT_MAX)):
    return {"db": db.state, "items": await repo.list_advisories(domain, limit)}


@router.get("/advisories/batches", tags=["이력"], summary="권고 이력 (시간대별 전체 노선 권고 묶음)")
async def advisory_batches(domain: str | None = None, limit: int = Query(20, ge=1, le=LIST_LIMIT_MAX)):
    return {"db": db.state, "items": await repo.list_batches(domain, limit)}


@router.get("/advisories/batches/{batch_id}", tags=["이력"], summary="묶음 1건의 노선별 권고")
async def advisory_batch(batch_id: int):
    if not db.state["available"]:
        raise HTTPException(503, f"DB에 연결되지 않았습니다: {db.state['error']}")
    item = await repo.get_batch(batch_id)
    if item is None:
        raise HTTPException(404, f"권고 묶음을 찾을 수 없습니다: {batch_id}")
    return item


@router.get("/advisories/{advisory_id}", tags=["이력"])
async def advisory_detail(advisory_id: int):
    if not db.state["available"]:
        raise HTTPException(503, f"DB에 연결되지 않았습니다: {db.state['error']}")
    item = await repo.get_advisory(advisory_id)
    if item is None:
        raise HTTPException(404, f"권고 이력을 찾을 수 없습니다: {advisory_id}")
    return item


@router.post("/advisories/{advisory_id}/review", tags=["이력"])
async def review(advisory_id: int, req: ReviewRequest):
    if not db.state["available"]:
        raise HTTPException(503, f"DB에 연결되지 않아 검토 결과를 저장할 수 없습니다: {db.state['error']}")
    saved = await repo.review_advisory(advisory_id, req.status, req.reviewer, req.note)
    if saved is None:
        raise HTTPException(404, f"권고 이력을 찾을 수 없습니다: {advisory_id}")
    if not saved["saved"]:
        # 검토는 한 번만 (이전 결정·사유를 덮어쓰지 않음). 결정을 바꾸려면 권고를 다시 만들어 검토
        label = REVIEW_LABELS.get(saved["review_status"], saved["review_status"])
        raise HTTPException(409, f"이미 {label}한 권고입니다: {advisory_id}. 결정을 바꾸려면 권고를 다시 받아 검토하세요")
    return {"id": advisory_id, "review_status": req.status}
