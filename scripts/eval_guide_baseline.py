"""
길안내 기준선 비교 (계획서 oh-evaluation.md Task E-13)

묻는 것: "혼잡도를 보고 경로를 추천"하는 것이 "가장 빠른 경로만 안내"하는 것보다 실제로 덜 붐비는 버스를 타게 하는가.

- 기준선: 가장 빠른 경로만 안내 (혼잡도를 보지 않음. 시간표만 있으면 되는 방식)
- 이 서비스: 가장 빠른 경로. 다만 예측 혼잡도가 뚜렷이 낮은 경로가 조금만 더 걸리면 그 경로를 추천
- 채점: 두 방식이 고른 경로의 **실제** 혼잡도 (그날 실제 구간 재차인원 ÷ 운행횟수 ÷ 정원). 예측값으로 채점하지 않음
- 대상: 혼잡도를 비교할 수 있는 경로가 둘 이상 나온 경우만 (예측하는 노선이 함께 다니는 구간).
  그 밖의 경우는 두 방식의 답이 같으므로 차이가 없음 → 전체 중 몇 건이 대상인지도 함께 적음

사용 (LLM·서버 없이 돎. 실데이터 필요)
  python scripts/eval_guide_baseline.py --name guide_baseline_1
결과: eval/results/<이름>.json
"""

import argparse
import datetime as dt
import itertools
import json
import sys
import time
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.config import CONGESTION_HIGH, CONGESTION_LEVELS, GUIDE_CROWD_MIN_GAP, GUIDE_CROWD_TRADEOFF_MIN  # noqa: E402
from app.domains.bus.adapter import BusAdapter  # noqa: E402
from app.domains.bus.advisor import congestion_level  # noqa: E402
from app.domains.bus.guide import GuideError, distance_m  # noqa: E402

MIN_GAP_M = 1500          # 출발·도착 정류장 사이 최소 거리 (너무 가까우면 걸어감)
PAIRS_PER_ROUTE_PAIR = 25  # 노선 쌍마다 살펴볼 출발·도착 조합 수 (고르게 뽑음)
HOURS = (7, 8, 9, 12, 15, 17, 18, 19)   # 출근·낮·퇴근
CROWDED = CONGESTION_HIGH  # 이 값 이상이면 '혼잡' 이상 (증차를 권고하는 기준과 같은 값)
LEVEL_ORDER = [label for _, label in CONGESTION_LEVELS]


def shared_pairs(guide) -> list[tuple[str, str]]:
    """예측하는 노선 둘 이상이 같은 순서로 지나는 (출발, 도착) 정류장 이름 쌍. 노선 쌍마다 고르게 뽑음"""
    pairs: dict[tuple[str, str], None] = {}
    for a, b in itertools.combinations(guide.routes, 2):
        seq_b = {}
        for s in guide.by_route[b]:
            seq_b.setdefault(s["name"], s["seq"])
        common = [s for s in guide.by_route[a] if s["name"] in seq_b]
        found = [(o["name"], d["name"]) for o, d in itertools.combinations(common, 2)
                 if seq_b[o["name"]] < seq_b[d["name"]] and distance_m(o["lat"], o["lng"], d["lat"], d["lng"]) >= MIN_GAP_M]
        step = max(len(found) // PAIRS_PER_ROUTE_PAIR, 1)
        for pair in found[::step][:PAIRS_PER_ROUTE_PAIR]:
            pairs.setdefault(pair)
    return list(pairs)


def actual_congestion(guide, option: dict, date) -> float | None:
    """경로의 실제 혼잡도: 탄 구간들 가운데 가장 높은 값. 실제 값이 없는 구간이 있으면 None"""
    worst = None
    for leg in option["legs"]:
        if leg.get("start_hour") is None:
            return None
        seg = guide._day(leg["route"], date)["segments"]
        ridden = seg[(seg["hour"] == leg["start_hour"]) & (seg["stop_seq"] >= leg["board"]["seq"]) & (seg["stop_seq"] < leg["alight"]["seq"])]
        value = ridden["congestion_actual"].max() if not ridden.empty else None
        if value is None or pd.isna(value):
            return None
        worst = float(value) if worst is None else max(worst, float(value))
    return worst


def mean(values: list[float]) -> float | None:
    return round(sum(values) / len(values), 4) if values else None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--name", required=True)
    p.add_argument("--start", default="2026-10-26", help="평가 첫날 (실제 값이 있는 날)")
    p.add_argument("--days", type=int, default=5)
    args = p.parse_args()

    adapter = BusAdapter()
    adapter.startup()
    guide = adapter.guide_engine
    guide._build()
    pairs = shared_pairs(guide)
    dates = [dt.date.fromisoformat(args.start) + dt.timedelta(days=i) for i in range(args.days)]
    print(f"출발·도착 조합 {len(pairs)}개 × 날 {len(dates)}개 × 시간대 {len(HOURS)}개", flush=True)

    rows, asked, answered, walk_only, t0 = [], 0, 0, 0, time.time()
    for (origin, dest), date, hour in itertools.product(pairs, dates, HOURS):
        asked += 1
        if asked % 1000 == 0:
            print(f"  {asked}건 · 비교 대상 {len(rows)}건 · {round(time.time() - t0)}초", flush=True)
        try:
            result = guide.find(date, hour, dest, origin=origin)
        except GuideError:
            continue
        options = result["options"]
        if result.get("walk_only"):
            walk_only += 1
            continue                       # 걸어가라는 답이 먼저인 쌍: 버스 경로가 함께 와도(#51 이후) 비교 대상이 아님 (이슈 #76-1)
        if not options:
            continue
        answered += 1
        rated = [o for o in options if o["max_congestion"] is not None and all(leg["predicted"] for leg in o["legs"])]
        fastest, pick = options[0], options[result["recommendation"]["index"]]
        if len(rated) < 2 or fastest not in rated:
            continue                       # 비교할 경로가 없으면 두 방식의 답이 같음
        base, ours = actual_congestion(guide, fastest, date), actual_congestion(guide, pick, date)
        if base is None or ours is None:
            continue
        rows.append({"origin": origin, "destination": dest, "date": f"{date}", "hour": hour,
                     "changed": pick is not fastest,
                     "fastest": {"routes": fastest["routes"], "min": fastest["total_min"], "pred": fastest["max_congestion"], "actual": round(base, 3)},
                     "pick": {"routes": pick["routes"], "min": pick["total_min"], "pred": pick["max_congestion"], "actual": round(ours, 3)}})

    changed = [r for r in rows if r["changed"]]
    better = [r for r in changed if r["pick"]["actual"] < r["fastest"]["actual"]]
    worse = [r for r in changed if r["pick"]["actual"] > r["fastest"]["actual"]]
    level = lambda v: congestion_level(v)
    summary = {
        "name": args.name, "dates": [f"{d}" for d in dates], "hours": list(HOURS), "pairs": len(pairs),
        "asked": asked, "answered": answered, "walk_only_skipped": walk_only,
        "comparable": len(rows),                       # 혼잡도를 비교할 경로가 둘 이상이고 실제 값이 있는 경우
        "changed": len(changed),                       # 그중 추천이 가장 빠른 경로와 달랐던 경우
        "all_comparable": {                            # 비교할 수 있는 경우 전체의 평균 (달라지지 않은 경우는 두 값이 같음)
            "baseline_actual_mean": mean([r["fastest"]["actual"] for r in rows]),
            "service_actual_mean": mean([r["pick"]["actual"] for r in rows]),
            "baseline_crowded": sum(r["fastest"]["actual"] >= CROWDED for r in rows),
            "service_crowded": sum(r["pick"]["actual"] >= CROWDED for r in rows),
        },
        "when_changed": {
            "baseline_actual_mean": mean([r["fastest"]["actual"] for r in changed]),
            "service_actual_mean": mean([r["pick"]["actual"] for r in changed]),
            "actually_less_crowded": len(better), "actually_more_crowded": len(worse),
            "same": len(changed) - len(better) - len(worse),
            "extra_minutes_mean": mean([r["pick"]["min"] - r["fastest"]["min"] for r in changed]),
            "baseline_crowded": sum(r["fastest"]["actual"] >= CROWDED for r in changed),
            "service_crowded": sum(r["pick"]["actual"] >= CROWDED for r in changed),
            "level_lowered": sum(LEVEL_ORDER.index(level(r["pick"]["actual"])) < LEVEL_ORDER.index(level(r["fastest"]["actual"])) for r in changed),
        },
        "rule": f"혼잡도가 {GUIDE_CROWD_MIN_GAP} 이상 낮은 경로가 {GUIDE_CROWD_TRADEOFF_MIN}분 이하로 더 걸리면 그 경로를 추천",
        "scored_by": "실제 혼잡도 (구간 재차인원 ÷ 운행횟수 ÷ 정원). 예측값으로 채점하지 않음",
        "limits": "예측하는 5개 노선이 함께 다니는 구간만 비교 대상. 소요 시간은 시간표 기준이라 실제 도착 시각으로 확인한 값이 아님",
        "seconds": round(time.time() - t0),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    out = ROOT / "eval/results" / f"{args.name}.json"
    out.write_text(json.dumps({"summary": summary, "rows": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("결과:", out)


if __name__ == "__main__":
    main()
