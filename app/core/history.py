# ==================================================
# 지난 검토 이력 → 다음 권고 (제출 점검표 #9)
# ==================================================
# 권고 API(공통 /advise, 버스 /advise/all)가 함께 씀. 이력 읽기는 DB, 정리는 도메인 어댑터(review_history)가 맡음.
# 이력은 참고용이라 읽기(repo.past_reviews)든 정리(review_history)든 실패하면 이력 없이(None) 권고는 그대로 냄.

import logging

from fastapi.concurrency import run_in_threadpool

from app.db import repository as repo

logger = logging.getLogger(__name__)


async def past_reviews_for(adapter, domain: str, advice: dict) -> dict | None:
    """같은 대상·시간대의 지난 검토 이력 → 카드용 요약. DB가 없거나 이력이 없거나 지원하지 않는 도메인은 None"""
    items = await repo.past_reviews(domain, advice.get("route", ""), advice.get("hour"), until=advice.get("date"))
    if not items:
        return None
    try:
        return await run_in_threadpool(adapter.review_history, advice, items)
    except Exception:  # noqa: BLE001 — 정리 단계 예외로 /advise 전체가 500이 되지 않게 (#62 리뷰 LOW, 2026-12-05)
        # 원인을 숨기지 않도록 traceback을 남김. 정리 로직 자체의 버그는 review_history를 직접 부르는 테스트가 잡음
        logger.warning("지난 검토 이력을 정리하지 못해 이력 없이 권고를 냅니다 (%s %s %s시)",
                       domain, advice.get("route"), advice.get("hour"), exc_info=True)
        return None
