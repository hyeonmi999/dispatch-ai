"""
인가대수 여유 실험  (docs/plans/park-next.md Task P-7 남은 문제, 2026-12-03 회의 근거)

시간대별 운행시간 표(중앙값)로 짠 계획은 그날 실제 한 바퀴가 조금만 길어도 인가대수를 넘습니다
(eval/results/runtime_compare_4.json: 평가 구간 335 노선·일 중 24일, runtime_compare_3은 300 중 23일, runtime_compare_2는 160 중 23일). 여유를 두는 두 방식을 같은 조건에서 비교합니다.

  운행시간을 길게 잡기   표를 중앙값 대신 상위 분위수(60·75·90%)로 만듦. 기준일·21일 규칙은 서비스 표와 같음
  인가대수를 적게 잡기   최적화 제약의 인가대수에서 1대·2대를 빼고 풂 (현행이 이미 그보다 많이 쓰는 순간은 현행까지 허용)

같은 날짜·같은 예측·같은 가중치(BUS_OPT_WEIGHTS = 서비스 기본값, 감차 허용)·같은 채점 행.
  과밀       실제 승객 기준 최대 혼잡도 0.8 이상인 노선·시간 비율 (backtest.py와 같은 채점)
  인가 초과  그날 당일 실측 한 바퀴(runtime_trip.parquet)로 다시 잰 새 인가대수 초과 (runtime_compare_2와 같은 방식,
             진짜 인가대수 기준. 당일 실측이 없는 시각은 서비스 표 값으로 채움)
기본 설정·서비스 표·backtest.json은 바꾸지 않습니다 (실험 옵션으로만).

출력: eval/results/fleet_margin_<name>.json
사용: python scripts/fleet_margin.py [--name 1]
먼저 실행: bash scripts/build_runtime_table.sh, python scripts/calibrate_p90.py
"""
import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import pandas as pd  # noqa: E402

from app.config import BUS_OPT_WEIGHTS, BUS_RUNTIME_LAG_DAYS, BUS_RUNTIME_TRIPS, BUS_TUNE_END, EVAL_RESULTS_DIR, MODELS_DIR  # noqa: E402
from app.domains.bus import runtime  # noqa: E402
from app.domains.bus.advisor import BusAdvisor  # noqa: E402
from app.domains.bus.backtest import ALL_HOURS, actual_peaks, current_plan, fleet_check, score_cells, summarize  # noqa: E402
from app.domains.bus.calibration import load_ratios  # noqa: E402
from app.domains.bus.data import BusDataset  # noqa: E402
from app.domains.bus.fleet import HOURS_PER_DAY, run_at  # noqa: E402
from app.domains.bus.forecaster import BusForecaster  # noqa: E402
from app.domains.bus.optimizer import collect_inputs, solve_cpsat  # noqa: E402
from compare_runtime import with_actual_run, with_fixed_run  # noqa: E402

VARIANTS = [
    {"name": "fixed", "label": "고정 운행시간 (P-7 전, 참고)", "quantile": None, "margin": 0, "fixed": True},
    {"name": "median", "label": "지금: 표 중앙값", "quantile": 0.5, "margin": 0},
    {"name": "q60", "label": "표 상위 60%", "quantile": 0.6, "margin": 0},
    {"name": "q75", "label": "표 상위 75%", "quantile": 0.75, "margin": 0},
    {"name": "q90", "label": "표 상위 90%", "quantile": 0.9, "margin": 0},
    {"name": "fleet_minus_1", "label": "중앙값 + 인가대수 1대 빼고", "quantile": 0.5, "margin": 1},
    {"name": "fleet_minus_2", "label": "중앙값 + 인가대수 2대 빼고", "quantile": 0.5, "margin": 2},
]


def quantile_run(table: pd.DataFrame, route: str, daytype: str, date, fixed: int):
    """분위수 표에서 날짜의 24칸 (기준일 ≤ 날짜 − 21일, 빈 칸은 고정값). 표가 맞지 않으면 고정값 정수"""
    asof = runtime.usable_asof(table, date, BUS_RUNTIME_LAG_DAYS)
    if asof is None:
        return fixed
    values = runtime.profile(table, route, daytype, asof)
    if all(v is None for v in values):
        return fixed
    return [int(round(v if v is not None else fixed)) for v in values]


def variant_inputs(timed: dict, variant: dict, tables: dict, dataset: BusDataset) -> dict:
    """서비스 입력(timed)에서 운행시간·인가대수만 바꾼 사본"""
    base = with_fixed_run(timed, dataset) if variant.get("fixed") else timed
    routes = {}
    for route, r in base["routes"].items():
        run = r["run_minutes"]
        if variant["quantile"] not in (None, 0.5):
            fixed = int(round(float(dataset.route_info_for(route, timed["daytype"]).get("run_minutes") or 0)))
            run = quantile_run(tables[variant["quantile"]], route, timed["daytype"], timed["date"], fixed)
        routes[route] = {**r, "run_minutes": run, "fleet_margin": variant["margin"]}     # 서비스 기본값과 별개로 안마다 지정
    return {**base, "routes": routes}


def over_summary(fleets: pd.DataFrame) -> dict:
    new = fleets[fleets["over_new"]]
    excess = (new["max_on_road"] - new["fleet"]).clip(lower=0)
    return {
        "new_over_days": int(len(new)),
        "le_1_bus": int((excess <= 1).sum()), "1_to_3_buses": int(((excess > 1) & (excess <= 3)).sum()),
        "gt_3_buses": int((excess > 3).sum()),
        "max_excess_buses": round(float(excess.max()), 1) if len(new) else 0.0,
        "by_route": {str(r): int(n) for r, n in new.groupby("route").size().items()},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", default="1")
    args = parser.parse_args()

    dataset = BusDataset("real")
    if dataset.runtime_table is None:
        raise SystemExit("운행시간 표가 없습니다. 먼저 실행: bash scripts/build_runtime_table.sh")
    forecaster = BusForecaster(dataset)
    if not forecaster.load():
        raise SystemExit("학습된 모델이 없습니다. 먼저 실행: python scripts/train_bus.py --mode real")
    ratios = load_ratios(MODELS_DIR / "bus" / "real" / "p90.json")
    if ratios is None:
        raise SystemExit("승객 수 상한 비율표가 없습니다. 먼저 실행: python scripts/calibrate_p90.py --mode real")
    advisor = BusAdvisor(None, forecaster, dataset)

    day_runs = pd.read_parquet(dataset.dir / BUS_RUNTIME_TRIPS)
    day_runs["date"] = pd.to_datetime(day_runs["date"])
    measured = {(str(route), date): dict(zip(g["hour"].astype(int), g["minutes"].astype(float)))
                for (route, date), g in day_runs.groupby(["route", "date"])}
    # 분위수 표: 서비스 표와 같은 하루 값·같은 기준일 규칙, 중앙값 자리에 분위수만 다름
    tables = {q: runtime.build_table(day_runs, quantile=q) for q in {v["quantile"] for v in VARIANTS} - {None, 0.5}}

    store = forecaster.store
    valid = [pd.Timestamp(d) for d in sorted(store.loc[store["split"] == "valid", "date"].unique())]
    tune_end = pd.Timestamp(BUS_TUNE_END)
    started = time.perf_counter()
    # 튜닝 구간에서 고르고 평가 구간에서 보고 (backtest.py와 같은 나눔. 평가 구간만 보고 고르면 그 구간에 맞춘 선택이 됨)
    windows = {"tune": [d for d in valid if d <= tune_end], "eval": [d for d in valid if d > tune_end]}
    out = {"weights": BUS_OPT_WEIGHTS, "windows": {}}
    for wname, dates in windows.items():
        out["windows"][wname] = run_window(dates, advisor, ratios, dataset, measured, tables)
    out["notes"] = NOTES
    path = EVAL_RESULTS_DIR / f"fleet_margin_{args.name}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    for wname, w in out["windows"].items():
        print_table(wname, w)
    print(f"\n{time.perf_counter() - started:.0f}초 · 저장: {path.relative_to(ROOT)}")


def run_window(dates, advisor, ratios, dataset, measured, tables) -> dict:
    cells = {v["name"]: [] for v in VARIANTS}
    fleets = {v["name"]: [] for v in VARIANTS}
    status = {v["name"]: Counter() for v in VARIANTS}
    errors, used = [], []
    for date in dates:
        timed = collect_inputs(advisor, ratios, dataset.routes, date, ALL_HOURS)
        peaks = actual_peaks(advisor, timed)
        if not peaks:
            advisor.clear_cache()
            continue
        used.append(date)
        actual, got = with_actual_run(timed, measured, date)
        for v in VARIANTS:
            inputs = variant_inputs(timed, v, tables, dataset)
            plan, st = solve_cpsat(inputs, BUS_OPT_WEIGHTS)
            status[v["name"]][st] += 1
            cells[v["name"]] += score_cells(timed, plan, peaks)
            fleets[v["name"]] += fleet_check(actual, plan)       # 진짜 인가대수·당일 실측 운행시간으로 잼
            for route, r in inputs["routes"].items():
                for h in range(HOURS_PER_DAY):
                    if r["current"][h] > 0 and got[route][h]:
                        errors.append({"variant": v["name"], "run": run_at(r["run_minutes"], h),
                                       "actual": measured[route, date][h]})
        advisor.clear_cache()

    err = pd.DataFrame(errors)
    now_cells = None
    rows = {}
    for v in VARIANTS:
        c, f = pd.DataFrame(cells[v["name"]]), pd.DataFrame(fleets[v["name"]])
        m = summarize(c, f)
        e = err[err["variant"] == v["name"]]
        d = e["run"] - e["actual"]
        rows[v["name"]] = {
            "label": v["label"], "quantile": v["quantile"], "fleet_margin": v["margin"],
            "overcrowded_pct": m["overcrowded_pct"], "overcrowded_cells": m["overcrowded_cells"],
            "total_trips": m["total_trips"], "trips_vs_current_pct": m["trips_vs_current_pct"],
            "changed_cells": m["changed_cells"],
            "over_measured_actual": over_summary(f),
            "runtime_vs_actual": {"mae": round(float(d.abs().mean()), 1), "bias": round(float(d.mean()), 1),
                                  "actual_longer_pct": round(float((d < 0).mean() * 100), 1), "cells": int(len(e))},
            "solver_status": dict(status[v["name"]]),
        }
        if now_cells is None:
            now_cells = c
    current = summarize(now_cells.assign(trips=now_cells["current"], congestion=now_cells["congestion_now"]),
                        pd.DataFrame(fleets[VARIANTS[0]["name"]]))

    return {"window": {"start": f"{min(used):%Y-%m-%d}", "end": f"{max(used):%Y-%m-%d}", "days": len(used),
                       "route_days": int(len(pd.DataFrame(fleets["median"])))},
            "current": {"overcrowded_pct": current["overcrowded_pct"], "total_trips": current["total_trips"]},
            "variants": rows}


NOTES = [
    "모든 안은 같은 날짜·예측·가중치(서비스 기본값, 감차 허용)·채점 행. 과밀은 실제 승객 기준(backtest.py와 같음)",
    "over_measured_actual = 그날 당일 실측 한 바퀴와 진짜 인가대수로 잰 새 초과 (runtime_compare_2와 같은 방식). "
    "le_1_bus·1_to_3_buses·gt_3_buses = 그날 가장 많은 순간에 넘은 대수",
    "분위수 표는 서비스 표와 같은 하루 값·최근 8주·같은 요일유형·기준일 ≤ 날짜 − 21일, 중앙값 자리에 분위수만 다름",
    "인가대수 빼기는 최적화 제약에서만. 현행이 이미 그보다 많이 쓰는 순간은 현행 값까지 허용(backtest.py와 같은 한도 규칙)",
    "runtime_vs_actual = 계획에 쓴 한 바퀴 − 당일 실측 (분). actual_longer_pct = 실측이 더 길었던 칸 비율",
    "windows.tune에서 고르고 windows.eval로 보고하는 것이 backtest.py와 같은 규칙 (구간 날짜는 각 windows.*.window)",
]


def print_table(wname: str, w: dict) -> None:
    print(f"\n[{wname}] {w['window']} · 현행 과밀 {w['current']['overcrowded_pct']:.2f}%")
    print(f"{'안':<26}{'과밀':>7}{'운행':>8}{'초과일':>7}{'≤1대':>6}{'1~3':>5}{'>3':>4}{'최대':>6}{'한바퀴 평균차':>12}{'실측이 더 김':>10}")
    for r in w["variants"].values():
        o, e = r["over_measured_actual"], r["runtime_vs_actual"]
        print(f"{r['label']:<26}{r['overcrowded_pct']:>6.2f}%{r['trips_vs_current_pct']:>+7.2f}%{o['new_over_days']:>7}"
              f"{o['le_1_bus']:>6}{o['1_to_3_buses']:>5}{o['gt_3_buses']:>4}{o['max_excess_buses']:>6}{e['bias']:>+12}{e['actual_longer_pct']:>10}%")

if __name__ == "__main__":
    main()
