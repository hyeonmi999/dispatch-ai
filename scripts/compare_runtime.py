"""
고정 운행시간 ↔ 시간대별 운행시간 비교  (이슈 #42 방법 1, docs/plans/park-next.md Task P-7)

같은 날짜·같은 예측·같은 가중치(BUS_OPT_WEIGHTS)에서 운행시간만 바꿔 봅니다.
  fixed   노선 기본정보의 고정 운행시간 (바꾸기 전)
  timed   출발 시각별 한 바퀴 운행시간 표 (3주 전까지의 실측, 바꾼 뒤. 계획에 쓰는 값)
  actual  그날 당일 실측 한 바퀴 (runtime_trip.parquet). 계획에는 못 쓰는 값이라 채점에만 씀
          그날 그 시각 실측이 없으면 timed 값으로 채우고, 채운 칸 수·비율을 결과(actual_coverage)에 적음

  0) 운행시간 오차: 같은 노선·날짜·출발 시각에서 fixed·timed가 actual과 얼마나 다른지 (MAE, 평균 차이)
  1) 현행 운행: 노선별 하루 중 도로 위 버스가 가장 많은 순간 (fixed / timed / actual로 잰 값), 인가대수를 넘는 날
  2) 최적화: fixed로 만든 계획 / timed로 만든 계획의 총 운행·변경·과밀(실제 승객), 인가대수 초과를
     timed로 잰 값과 actual로 잰 값 둘 다. timed 계획을 timed로 재면 제약으로 풀었으니 초과 0이 당연하고,
     actual로 잰 값이 계획 밖에서 본 확인입니다 (PR #45 리뷰 HIGH).
  3) 출퇴근 시각 필요 버스 수가 왜 바뀌는지: 가장 많은 순간에 도로 위에 있는 버스를 출발 시각(그 시각 전·그 시각·후)으로 나눔

출력: eval/results/runtime_compare_<name>.json
사용: python scripts/compare_runtime.py [--name 2] [--start 2026-09-29] [--end 2026-11-01]
     (runtime_compare_1.json은 당일 실측 확인을 넣기 전 결과라 덮지 않음)
먼저 실행: bash scripts/build_runtime_table.sh, python scripts/calibrate_p90.py
"""
import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import pandas as pd  # noqa: E402

from app.config import (  # noqa: E402
    BUS_OPT_WEIGHTS, BUS_RUNTIME_LAG_DAYS, BUS_RUNTIME_TRIPS, BUS_RUNTIME_WEEKS, BUS_TUNE_END, EVAL_RESULTS_DIR, MODELS_DIR,
)
from app.domains.bus.advisor import BusAdvisor  # noqa: E402
from app.domains.bus.backtest import ALL_HOURS, actual_peaks, current_plan, fleet_check, score_cells, summarize  # noqa: E402
from app.domains.bus.calibration import load_ratios  # noqa: E402
from app.domains.bus.data import BusDataset  # noqa: E402
from app.domains.bus.fleet import HOURS_PER_DAY, checkpoints, minutes_on_road, on_road, peak_on_road, run_at  # noqa: E402
from app.domains.bus.forecaster import BusForecaster  # noqa: E402
from app.domains.bus.optimizer import collect_inputs, solve_cpsat  # noqa: E402

PEAK_HOURS = [7, 8, 17, 18]     # 출발 시각별 필요 버스 수를 따로 보여 줄 출퇴근 시간대
HOUR_BANDS = {"새벽 4~6시": range(4, 7), "아침 7~9시": range(7, 10), "낮 10~15시": range(10, 16),
              "저녁 16~19시": range(16, 20), "밤 20~23시": range(20, 24), "심야 0~3시": range(0, 4)}


def with_fixed_run(inputs: dict, dataset: BusDataset) -> dict:
    """같은 입력에서 운행시간만 노선 기본정보의 고정값으로 바꾼 사본"""
    routes = {}
    for route, r in inputs["routes"].items():
        fixed = dataset.route_info_for(route, inputs["daytype"]).get("run_minutes")
        routes[route] = {**r, "run_minutes": int(round(float(fixed or 0)))}
    return {**inputs, "routes": routes}


def with_actual_run(inputs: dict, measured: pd.DataFrame, date) -> tuple[dict, dict]:
    """같은 입력에서 운행시간만 그날 당일 실측으로 바꾼 사본과, 노선별 시각마다 실측 여부

    당일 실측이 없는 시각(그 시각 출발이 없었거나 버린 날)은 계획에 쓴 timed 값으로 채웁니다.
    """
    routes, got = {}, {}
    for route, r in inputs["routes"].items():
        day = measured.get((route, pd.Timestamp(date)), {})
        run = [int(round(day[h])) if h in day else int(run_at(r["run_minutes"], h)) for h in range(HOURS_PER_DAY)]
        routes[route] = {**r, "run_minutes": run}
        got[route] = [h in day for h in range(HOURS_PER_DAY)]
    return {**inputs, "routes": routes}, got


def actual_coverage(coverage: dict, measured_cells: int) -> dict:
    """actual(당일 실측)로 잰 대수에서 당일 실측이 없어 timed 값으로 채운 칸 수 (PR #45 재리뷰 LOW: 머리말엔 적는다고 했지만 안 적었음)

    coverage: (노선, 출발 시각) → [출발이 있던 날, 그중 당일 실측이 있던 날]
    """
    departures = sum(c[0] for c in coverage.values())
    measured = sum(c[1] for c in coverage.values())
    filled = {}
    for (route, hour), (n, got) in sorted(coverage.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        if n > got:
            filled.setdefault(route, {})[str(hour)] = {"departure_days": n, "filled_days": n - got}
    return {
        "departure_cells": int(measured_cells),
        "departure_cells_all": int(departures),
        "filled_cells": int(departures - measured),
        "filled_pct": round(100.0 * (departures - measured) / departures, 2) if departures else 0.0,
        "filled_by_route_hour": filled,
        "note": "accuracy는 그날 그 시각 출발이 있고 당일 실측 한 바퀴가 있는 노선·날짜·시각만(departure_cells). "
                "actual로 잰 대수는 출발이 있는 칸(departure_cells_all) 중 당일 실측이 없는 칸(filled_cells)을 timed 값으로 채움. "
                "filled_by_route_hour = 노선·출발 시각별 출발이 있던 날과 그중 채운 날",
    }


def peak_split(trips: list[float], run, hour: int) -> dict:
    """hour 시 필요 버스 수(가장 많은 순간)와 그 순간 도로 위 버스를 출발 시각으로 나눈 값"""
    minute = max(checkpoints(run, [hour]), key=lambda m: on_road(trips, run, m))
    part = lambda hs: sum(trips[h] * minutes_on_road(h, run, minute) for h in hs) / 60.0  # noqa: E731
    return {"peak_minute": minute, "on_road": on_road(trips, run, minute),
            "from_before": part(range(0, hour)), "from_hour": part([hour]),
            "from_after": part(range(hour + 1, HOURS_PER_DAY))}


def needed_by_hour(inputs: dict, plan: dict, hours: list[int]) -> dict:
    """{(노선, 시간): 그 시간 출발이 영향을 주는 동안 도로 위 버스 최대 대수}"""
    out = {}
    for route, r in inputs["routes"].items():
        trips = [float(t) for t in r["current"]]
        for hour in r["cells"]:
            trips[hour] = plan[route, hour]
        for hour in hours:
            if hour in r["cells"]:
                out[route, hour] = peak_on_road(trips, r["run_minutes"], hour)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", default="2")
    parser.add_argument("--start", default=None, help="첫 날 (기본: 평가 구간 첫날 = BUS_TUNE_END 다음 날)")
    parser.add_argument("--end", default=None, help="마지막 날 (기본: 검증 구간 끝)")
    args = parser.parse_args()

    dataset = BusDataset("real")
    if dataset.runtime_table is None:
        raise SystemExit("운행시간 표가 없습니다. 먼저 실행: bash scripts/build_runtime_table.sh")
    forecaster = BusForecaster(dataset)
    if not forecaster.load():
        raise SystemExit("학습된 모델이 없습니다. 먼저 실행: python scripts/train_bus.py --mode real")
    table = load_ratios(MODELS_DIR / "bus" / "real" / "p90.json")
    if table is None:
        raise SystemExit("승객 수 상한 비율표가 없습니다. 먼저 실행: python scripts/calibrate_p90.py --mode real")
    advisor = BusAdvisor(None, forecaster, dataset)
    trips_path = dataset.dir / BUS_RUNTIME_TRIPS
    if not trips_path.exists():
        raise SystemExit(f"당일 실측 한 바퀴 파일이 없습니다 ({BUS_RUNTIME_TRIPS}). 먼저 실행: bash scripts/build_runtime_table.sh")
    day_runs = pd.read_parquet(trips_path)
    day_runs["date"] = pd.to_datetime(day_runs["date"])
    measured = {(str(route), date): dict(zip(g["hour"].astype(int), g["minutes"].astype(float)))
                for (route, date), g in day_runs.groupby(["route", "date"])}

    store = forecaster.store
    dates = sorted(store.loc[store["split"] == "valid", "date"].unique())
    start = pd.Timestamp(args.start) if args.start else pd.Timestamp(BUS_TUNE_END) + pd.Timedelta(days=1)
    end = pd.Timestamp(args.end) if args.end else pd.Timestamp(dates[-1])
    dates = [pd.Timestamp(d) for d in dates if start <= pd.Timestamp(d) <= end]

    started = time.perf_counter()
    fleets = {k: [] for k in ("current_fixed", "current_timed", "current_actual", "fixed_plan_fixed", "fixed_plan_timed",
                              "fixed_plan_actual", "timed_plan_timed", "timed_plan_actual")}
    cells = {k: [] for k in ("current", "fixed_plan", "timed_plan")}
    needs, errors, splits, asofs, used_profile, used_dates = [], [], [], set(), 0, []
    coverage = {}   # (노선, 출발 시각) → [출발이 있던 날, 그중 당일 실측이 있던 날]
    for date in dates:
        timed = collect_inputs(advisor, table, dataset.routes, date, ALL_HOURS)
        peaks = actual_peaks(advisor, timed)
        if not peaks:
            advisor.clear_cache()
            continue
        fixed = with_fixed_run(timed, dataset)
        actual, got_actual = with_actual_run(timed, measured, date)
        used_dates.append(date)
        used_profile += sum(1 for r in timed["routes"].values() if not isinstance(r["run_minutes"], int))
        for route in timed["routes"]:
            got = dataset.run_profile(route, timed["daytype"], date, dataset.route_info_for(route, timed["daytype"]).get("run_minutes"))
            if got:
                asofs.add(f"{got[1]:%Y-%m-%d}")

        now = current_plan(timed)
        plan_f = solve_cpsat(fixed, BUS_OPT_WEIGHTS)[0]
        plan_t = solve_cpsat(timed, BUS_OPT_WEIGHTS)[0]
        fleets["current_fixed"] += fleet_check(fixed, now)
        fleets["current_timed"] += fleet_check(timed, now)
        fleets["fixed_plan_fixed"] += fleet_check(fixed, plan_f)
        fleets["fixed_plan_timed"] += fleet_check(timed, plan_f)
        fleets["timed_plan_timed"] += fleet_check(timed, plan_t)
        fleets["current_actual"] += fleet_check(actual, now)
        fleets["fixed_plan_actual"] += fleet_check(actual, plan_f)
        fleets["timed_plan_actual"] += fleet_check(actual, plan_t)
        for route, r in timed["routes"].items():
            for h in range(HOURS_PER_DAY):
                if r["current"][h] > 0:
                    c = coverage.setdefault((route, h), [0, 0])
                    c[0] += 1
                    c[1] += int(got_actual[route][h])
                if r["current"][h] > 0 and got_actual[route][h]:
                    errors.append({"route": route, "date": date, "hour": h, "trips": r["current"][h],
                                   "fixed": fixed["routes"][route]["run_minutes"], "timed": run_at(r["run_minutes"], h),
                                   "timed_source": r["run_source"][h],
                                   "actual": measured[route, pd.Timestamp(date)][h]})
            trips_now = [float(t) for t in r["current"]]
            for h in PEAK_HOURS:
                if h in r["cells"]:
                    for kind, src in (("fixed", fixed), ("timed", timed), ("actual", actual)):
                        splits.append({"route": route, "date": date, "hour": h, "kind": kind,
                                       **peak_split(trips_now, src["routes"][route]["run_minutes"], h)})
        cells["current"] += score_cells(timed, now, peaks)
        cells["fixed_plan"] += score_cells(timed, plan_f, peaks)
        cells["timed_plan"] += score_cells(timed, plan_t, peaks)
        for (route, hour), v in needed_by_hour(fixed, now, PEAK_HOURS).items():
            needs.append({"date": date, "route": route, "hour": hour, "fixed": v,
                          "timed": needed_by_hour(timed, now, [hour]).get((route, hour)),
                          "actual": needed_by_hour(actual, now, [hour]).get((route, hour)),
                          "run_actual": actual["routes"][route]["run_minutes"][hour],
                          "fleet": timed["routes"][route]["fleet"],
                          "run_fixed": fixed["routes"][route]["run_minutes"],
                          "run_timed": (timed["routes"][route]["run_minutes"][hour]
                                        if not isinstance(timed["routes"][route]["run_minutes"], int)
                                        else timed["routes"][route]["run_minutes"])})
        advisor.clear_cache()

    f = {k: pd.DataFrame(v) for k, v in fleets.items()}
    need = pd.DataFrame(needs)
    err = pd.DataFrame(errors)
    split = pd.DataFrame(splits)

    def error_stats(x: pd.DataFrame) -> dict:
        """fixed·timed가 당일 실측과 다른 정도 (분). bias = 값 − 실측의 평균 (음수 = 실제보다 짧게 봄)"""
        w = x["trips"]
        out = {"cells": int(len(x)), "actual_median": round(float(x["actual"].median()), 1)}
        for k in ("fixed", "timed"):
            d = x[k] - x["actual"]
            out[f"{k}_mae"] = round(float(d.abs().mean()), 1)
            out[f"{k}_mae_trip_weighted"] = round(float((d.abs() * w).sum() / w.sum()), 1)
            out[f"{k}_bias"] = round(float(d.mean()), 1)
            out[f"{k}_short_by_15min_pct"] = round(float((d < -15).mean() * 100), 1)
        out["timed_closer_pct"] = round(float(((x["timed"] - x["actual"]).abs() < (x["fixed"] - x["actual"]).abs()).mean() * 100), 1)
        return out

    band_of = {h: name for name, hs in HOUR_BANDS.items() for h in hs}
    err["band"] = err["hour"].map(band_of)
    accuracy = {
        "all": error_stats(err),
        "timed_from_table_only": error_stats(err[err["timed_source"] == "table"]),
        "by_band": {b: error_stats(g) for b, g in err.groupby("band", sort=False)},
        "by_route": {r: error_stats(g) for r, g in err.groupby("route")},
        "by_route_hour_median": {
            r: {str(h): {"fixed": int(gh["fixed"].iloc[0]), "timed": float(gh["timed"].median()),
                         "actual": round(float(gh["actual"].median()), 1), "days": int(len(gh))}
                for h, gh in g.groupby("hour")}
            for r, g in err.groupby("route")},
    }

    def split_mean(x: pd.DataFrame) -> dict:
        return {"buses_needed_mean": round(float(x["on_road"].mean()), 1),
                "peak_minute_median": f"{int(x['peak_minute'].median()) // 60:02d}:{int(x['peak_minute'].median()) % 60:02d}",
                "from_before_hour_mean": round(float(x["from_before"].mean()), 1),
                "from_hour_mean": round(float(x["from_hour"].mean()), 1),
                "from_after_hour_mean": round(float(x["from_after"].mean()), 1)}

    by_route = {}
    for route in sorted(f["current_timed"]["route"].unique()):
        pick = lambda k: f[k][f[k]["route"] == route]  # noqa: E731
        n = need[need["route"] == route]
        by_route[route] = {
            "fleet": int(pick("current_timed")["fleet"].iloc[0]),
            "days": int(len(pick("current_timed"))),
            "current_max_on_road_fixed_mean": round(float(pick("current_fixed")["max_on_road"].mean()), 1),
            "current_max_on_road_timed_mean": round(float(pick("current_timed")["max_on_road"].mean()), 1),
            "current_max_on_road_actual_mean": round(float(pick("current_actual")["max_on_road"].mean()), 1),
            "current_over_days_fixed": int(pick("current_fixed")["over"].sum()),
            "current_over_days_timed": int(pick("current_timed")["over"].sum()),
            "current_over_days_actual": int(pick("current_actual")["over"].sum()),
            "fixed_plan_new_over_days_timed": int(pick("fixed_plan_timed")["over_new"].sum()),
            "timed_plan_new_over_days_timed": int(pick("timed_plan_timed")["over_new"].sum()),
            "fixed_plan_new_over_days_actual": int(pick("fixed_plan_actual")["over_new"].sum()),
            "timed_plan_new_over_days_actual": int(pick("timed_plan_actual")["over_new"].sum()),
            "peak_hours": {
                str(h): {"run_fixed": int(g["run_fixed"].iloc[0]), "run_timed_median": float(g["run_timed"].median()),
                         "run_actual_median": float(g["run_actual"].median()),
                         "buses_needed_fixed_mean": round(float(g["fixed"].mean()), 1),
                         "buses_needed_timed_mean": round(float(g["timed"].mean()), 1),
                         "buses_needed_actual_mean": round(float(g["actual"].mean()), 1),
                         "why": {kind: split_mean(split[(split["route"] == route) & (split["hour"] == h) & (split["kind"] == kind)])
                                 for kind in ("fixed", "timed", "actual")}}
                for h, g in n.groupby("hour")
            },
        }

    def fleet_total(key: str) -> dict:
        x = f[key]
        excess = (x["max_on_road"] - x["fleet"]).clip(lower=0)
        new = x[x["over_new"]]
        over = (new["max_on_road"] - new["fleet"]).clip(lower=0)
        return {"route_days": int(len(x)), "over_days": int(x["over"].sum()), "new_over_days": int(x["over_new"].sum()),
                "max_excess_buses": round(float(excess.max()), 1),
                # 새 초과가 난 날, 하루 중 가장 많은 순간에 인가대수를 몇 대 넘었나 (소수 = 시간당 고르게 출발한다고 본 평균 대수)
                "new_over_excess": {"le_1_bus": int((over <= 1).sum()), "1_to_3_buses": int(((over > 1) & (over <= 3)).sum()),
                                    "gt_3_buses": int((over > 3).sum())},
                "new_over_by_route": {str(r): int(n) for r, n in new.groupby("route").size().items()},
                "worst": [{"date": f"{row.date:%Y-%m-%d}", "route": row.route, "max_on_road": round(float(row.max_on_road), 1),
                           "fleet": int(row.fleet)}
                          for row in new.assign(e=new["max_on_road"] - new["fleet"]).nlargest(3, "e").itertuples()]}

    # 문서에 인용하는 표 값의 출처: 마지막 기준일 표의 평일 24칸 (그 외 기준일은 runtime_table.parquet)
    rt = dataset.runtime_table
    latest = rt["asof"].max()
    last_weekday = rt[(rt["asof"] == latest) & (rt["daytype"] == "weekday")]
    table_latest = {"asof": f"{latest:%Y-%m-%d}", "daytype": "weekday",
                    "routes": {r: {str(int(h)): float(m) for h, m in zip(g["hour"], g["minutes"])}
                               for r, g in last_weekday.groupby("route")}}

    out = {
        "window": {"start": f"{min(used_dates):%Y-%m-%d}", "end": f"{max(used_dates):%Y-%m-%d}",
                   "days": int(f["current_timed"]["date"].nunique())},
        "runtime_rule": f"날짜 D에는 기준일 ≤ D − {BUS_RUNTIME_LAG_DAYS}일인 표, 최근 {BUS_RUNTIME_WEEKS}주 같은 요일유형 중앙값",
        "runtime_asof_used": sorted(asofs),
        "route_days_with_profile": used_profile,
        "actual_coverage": actual_coverage(coverage, len(errors)),
        "weights": BUS_OPT_WEIGHTS,
        "accuracy": accuracy,
        "by_route": by_route,
        "fleet": {k.replace("_fixed", "_measured_fixed").replace("_timed", "_measured_timed").replace("_actual", "_measured_actual"):
                  fleet_total(k) for k in fleets},
        "plans": {
            "current": {**summarize(pd.DataFrame(cells["current"]), f["current_timed"]),
                        "fleet_measured_actual": fleet_total("current_actual")},
            "fixed_plan": {**summarize(pd.DataFrame(cells["fixed_plan"]), f["fixed_plan_timed"]),
                           "fleet_measured_actual": fleet_total("fixed_plan_actual")},
            "timed_plan": {**summarize(pd.DataFrame(cells["timed_plan"]), f["timed_plan_timed"]),
                           "fleet_measured_actual": fleet_total("timed_plan_actual")},
        },
        "table_latest": table_latest,
        "notes": [
            "plans의 fleet_over_*는 시간대별 표(timed)로 잰 값. timed_plan은 그 표를 제약으로 풀었으므로 timed로 재면 초과 0이 당연함",
            "fleet_measured_actual = 그날 당일 실측 한 바퀴로 다시 잰 인가대수 초과 (계획 밖 확인, PR #45 리뷰 HIGH)",
            "새 초과(new_over) = 같은 운행시간으로 잰 현행에는 없던 초과. 현행이 이미 넘는 순간은 현행 값까지 허용 (backtest.py와 같은 기준)",
            "과밀은 실제 승객 기준 최대 혼잡도 0.8 이상인 노선·시간 비율 (backtest.py와 같은 채점)",
            "peak_hours의 필요 버스 수는 현행 운행횟수를 그대로 둘 때 그 시각 출발이 영향을 주는 동안의 최대 대수. "
            "why는 그 최대 순간에 도로 위 버스를 출발 시각(그 시각 전·그 시각·후)으로 나눈 평균 (운행횟수는 같고 운행시간만 다름)",
            "accuracy의 bias = 값 − 당일 실측 평균(분). 음수면 실제보다 짧게 본 것 = 버스가 모자란 계획이 나올 수 있음",
            "table_latest = 마지막 기준일 표의 평일 값 (문서에 인용하는 시각별 분의 출처)",
        ],
    }
    path = EVAL_RESULTS_DIR / f"runtime_compare_{args.name}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"{out['window']} · 표 기준일 {out['runtime_asof_used']} · {time.perf_counter() - started:.0f}초")
    print("\n운행시간 오차 (당일 실측 대비, 분)   고정 MAE   표 MAE   고정 평균차   표 평균차   표가 더 가까움")
    for name, m in [("전체", accuracy["all"])] + list(accuracy["by_band"].items()):
        print(f"{name:<14}{m['cells']:>6}칸{m['fixed_mae']:>10}{m['timed_mae']:>9}{m['fixed_bias']:>+12}{m['timed_bias']:>+11}{m['timed_closer_pct']:>12}%")
    print(f"\n{'노선':<5}{'인가':>5}{'현행 최대(고정/표/당일)':>24}{'고정 계획 새 초과(표/당일)':>22}{'표 계획 새 초과(표/당일)':>22}")
    for route, m in by_route.items():
        print(f"{route:<5}{m['fleet']:>5}{m['current_max_on_road_fixed_mean']:>10}/{m['current_max_on_road_timed_mean']}/{m['current_max_on_road_actual_mean']:<10}"
              f"{m['fixed_plan_new_over_days_timed']:>10}/{m['fixed_plan_new_over_days_actual']:<10}"
              f"{m['timed_plan_new_over_days_timed']:>10}/{m['timed_plan_new_over_days_actual']}")
    print("\n계획          과밀 비율   총 운행   현행 대비   변경   새 초과(표로 잼)  새 초과(당일 실측으로 잼)")
    for name, m in out["plans"].items():
        print(f"{name:<12}{m['overcrowded_pct']:>8.2f}%{m['total_trips']:>10,.0f}{m['trips_vs_current_pct']:>+9.1f}%"
              f"{m['changed_cells']:>7,}{m['fleet_over_new_days']:>12}{m['fleet_measured_actual']['new_over_days']:>18}")
    print(f"\n저장: {path.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
