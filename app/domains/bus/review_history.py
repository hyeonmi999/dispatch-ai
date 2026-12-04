# ==================================================
# 지난 검토 이력 → 다음 권고  (제출 점검표 #9, P5 "누가 왜 승인·반려했는지 남기고 다음 판단에 쓴다")
# ==================================================
# 권고를 낼 때 같은 노선·같은 시간대·같은 요일유형의 지난 권고 중 담당자가 검토한 것을 모아 카드에 함께 보여 줍니다.
# 그 날짜의 실측이 이미 있으면 "그때 실제로 붐볐는지"를 붙여, 지난 승인·반려가 맞았는지 담당자가 되돌아볼 수 있게 합니다.
#   예) "반려한 증차 권고 2건 중 1건은 실제로 과밀(0.8 이상)이었음"
#
# 권고 숫자(운행횟수·간격·신뢰도)는 바꾸지 않습니다. 이유:
#   - 같은 노선·시간대의 검토 건수가 적어(시연 기준 수 건) 숫자를 움직일 근거가 되지 못함
#   - 반려가 쌓였다고 증차를 자동으로 줄이면, 실제로 붐비는데도 권고가 사라지는 되먹임이 생김
#   - 결정은 담당자 몫(needs_review). 이력은 판단 재료로만 주고, 반려 사유를 다음 담당자가 읽게 함

from collections.abc import Callable

from app.config import CONGESTION_HIGH, PAST_REVIEW_LIMIT

STATUS_LABELS = {"approved": "승인", "held": "보류", "rejected": "반려"}
# 증차와 "인가대수 한계로 못 늘림"은 같은 판단(더 보내야 함)으로 묶어 셈
ACTION_FAMILY = {"increase": "increase", "increase_limited": "increase", "decrease": "decrease", "keep": "keep"}
FAMILY_LABELS = {"increase": "증차", "decrease": "감차", "keep": "유지"}
SHOW_ITEMS = 5


def summarize(action: str, items: list[dict], actual_at: Callable[[str, int], float | None]) -> dict:
    """items: 같은 노선·시간대·요일유형의 검토된 지난 권고 (최근 검토부터). 날짜마다 가장 최근 검토만 씀
    actual_at(date, hour) → 그날 그 시간대 실측 최대 혼잡도 (실측이 없으면 None)
    """
    family = ACTION_FAMILY.get(action, action)
    # 이미 같은 요일유형·권고 날짜 이전으로 거른 목록에서 최근 PAST_REVIEW_LIMIT건만 씀 (거른 뒤 자름, #62 리뷰 LOW).
    # 실측 조회(actual_at)도 이 건수를 넘지 않음
    items = items[:PAST_REVIEW_LIMIT]
    # 같은 날 권고를 여러 번 만들어 검토했으면 마지막 검토 하나만 셈 (같은 날을 두 번 세면 건수가 부풀려짐)
    latest, seen = [], set()
    for it in items:
        if it["date"] not in seen:
            seen.add(it["date"])
            latest.append(it)
    rows = []
    for it in latest:
        actual = actual_at(it["date"], it["hour"])
        rows.append({**it, "family": ACTION_FAMILY.get(it["action"], it["action"]),
                     "actual_congestion": None if actual is None else round(float(actual), 3),
                     "actual_crowded": None if actual is None else bool(actual >= CONGESTION_HIGH)})
    counts = {k: sum(r["review_status"] == k for r in rows) for k in STATUS_LABELS}
    same = [r for r in rows if r["family"] == family]
    same_counts = {k: sum(r["review_status"] == k for r in same) for k in STATUS_LABELS}

    # 실측이 있는 지난 증차 권고: 반려·보류했는데 실제로 붐빈 날 / 승인했는데 실제로는 붐비지 않은 날
    inc = [r for r in rows if r["family"] == "increase" and r["actual_crowded"] is not None]
    hindsight = {
        "increase_with_actual": len(inc),
        "declined_but_crowded": sum(r["review_status"] != "approved" and r["actual_crowded"] for r in inc),
        "approved_not_crowded": sum(r["review_status"] == "approved" and not r["actual_crowded"] for r in inc),
    }

    notes = []
    if rows:
        notes.append(f"같은 노선·시간대·요일유형의 지난 검토 {len(rows)}건: "
                     + " · ".join(f"{STATUS_LABELS[k]} {v}" for k, v in counts.items() if v))
    if same:
        notes.append(f"이번과 같은 {FAMILY_LABELS.get(family, family)} 권고 {len(same)}건: "
                     + " · ".join(f"{STATUS_LABELS[k]} {v}" for k, v in same_counts.items() if v))
    if hindsight["declined_but_crowded"]:
        notes.append(f"반려·보류한 증차 권고 중 {hindsight['declined_but_crowded']}건은 실제로 과밀"
                     f"(혼잡도 {CONGESTION_HIGH:g} 이상)이었습니다")
    if hindsight["approved_not_crowded"]:
        notes.append(f"승인한 증차 권고 중 {hindsight['approved_not_crowded']}건은 실제로는 과밀이 아니었습니다")
    reason = next((r for r in rows if (r.get("reviewer_note") or "").strip()), None)
    if reason:
        notes.append(f"최근 사유 ({reason['date']} {STATUS_LABELS[reason['review_status']]}): {reason['reviewer_note'].strip()}")

    return {
        "basis": "같은 노선·같은 시간대·같은 요일유형의 지난 권고 중 담당자가 검토한 것 (날짜마다 마지막 검토). 권고 숫자는 바꾸지 않음",
        "n": len(rows),
        "counts": counts,
        "same_action": {"action": family, "n": len(same), "counts": same_counts},
        "hindsight": hindsight,
        "items": [{k: r[k] for k in ("id", "date", "action", "review_status", "reviewer_note",
                                     "actual_congestion", "actual_crowded")} for r in rows[:SHOW_ITEMS]],
        "notes": notes,
    }
