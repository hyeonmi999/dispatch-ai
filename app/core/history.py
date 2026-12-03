# ==================================================
# 지난 검토 이력 → 다음 권고 (제출 점검표 #9)
# ==================================================
# 권고 API(공통 /advise, 버스 /advise/all)가 함께 씀. 이력 읽기는 DB, 정리는 도메인 어댑터(review_history)가 맡음.

from fastapi.concurrency import run_in_threadpool

from app.db import repository as repo


async def past_reviews_for(adapter, domain: str, advice: dict) -> dict | None:
    """같은 대상·시간대의 지난 검토 이력 → 카드용 요약. DB가 없거나 이력이 없거나 지원하지 않는 도메인은 None"""
    items = await repo.past_reviews(domain, advice.get("route", ""), advice.get("hour"))
    return await run_in_threadpool(adapter.review_history, advice, items) if items else None
