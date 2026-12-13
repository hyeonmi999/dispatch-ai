# ==================================================
# 버스 도메인 어댑터 (1차 스프린트)
# ==================================================
# 공통 API(/api/bus/predict·ask·advise) + 지도 대시보드용 부가 API
#   GET /api/bus/meta                         데이터 기간·노선 목록·평가 지표
#   GET /api/bus/routes/{route}/geometry      노선 경로·정류소·구간 좌표
#   GET /api/bus/routes/{route}/timeseries    24시간 실제/예측/베이스라인 + 시간대별 최대 혼잡도
#   GET /api/bus/overview?date=&hour=         전체 노선 구간별 혼잡도 (지도 색칠)
#   POST /api/bus/simulate                    배차간격을 바꿨을 때의 구간별 혼잡도
#   POST /api/bus/optimize                    전 노선 운행횟수를 인가대수 안에서 한꺼번에 권고 (실행마다 이력 저장)
#   GET /api/bus/optimize/runs                최적화 실행 이력
#   GET /api/bus/backtest                     배차 방식 성능 비교 (eval/results/backtest.json)
#   GET /api/bus/traffic/alerts               실시간 사고·정체 알림 (TOPIS, 실시간 / 기록 다시 보기, needs_review)
#   GET /api/bus/traffic/snapshots            받아 둔 실시간 기록 목록

import datetime as dt
import logging
import subprocess
import sys
from functools import cached_property
from typing import Literal

import pandas as pd
from fastapi import APIRouter, File, Form, HTTPException, Query, Response, UploadFile
from pydantic import ValidationError
from app.core.schemas import DocumentRole
from fastapi.concurrency import run_in_threadpool

from app.config import (
    BUS_RUNTIME_WEEKS, DOCUMENT_LIST_LIMIT, DOCUMENT_LIST_MAX_LIMIT, MAX_DOCUMENT_BYTES,
    DRIFT_LIST_LIMIT, DRIFT_MAE_RATIO, DRIFT_MIN_DAYS, DRIFT_P90_COVERAGE_MIN,
    GUIDE_DATE_FALLBACK_WEEKS, GUIDE_SEARCH_LIMIT_MAX, LIST_LIMIT_MAX, OPTIMIZE_RUNS_LIMIT, ROUTE_INFO_KEY_STOPS,
    ROUTE_INFO_PLAN_LOOKBACK_DAYS,
    TOPIS_DIR, TOPIS_SNAPSHOT_LIMIT,
)
from app.core.domain import DomainAdapter
from app.domains.bus.advisor import BusAdvisor, _num, congestion_level, departures_by_hour
from app.domains.bus.data import BusDataset
from app.core.documents import (
    Documents, DocumentFields, DocumentInfo, DocumentList, DocumentUpdate, require_document_admin,
)
from app.domains.bus.forecaster import BusForecaster
from app.domains.bus.guide import BusGuide, GuideError
from app.db import database as db
from app.db import repository as repo
from app.core.history import past_reviews_for
from app.domains.bus.calibration import load_ratios
from app.domains.bus.backtest import backtest_summary
from app.domains.bus import drift as drift_results, review_history     # 메서드 drift와 이름이 겹치지 않게 (이슈 #75-8)
from app.domains.bus.features import daytype_of
from app.domains.bus.topis import TopisError, list_snapshots
from app.domains.bus.traffic import TrafficAlerts, plan_from
from app.domains.bus.optimizer import optimize
from app.domains.bus.schemas import (
    BusAdviseAllRequest, BusAdviseRequest, BusBacktestResponse, BusDriftCheck, BusDriftList, BusDriftReviewRequest, BusGuideRequest, BusGuideResponse, BusOptimizeRequest, BusOptimizeResponse, BusOptimizeRunList,
    BusPredictRequest, BusRouteInfoRequest, BusRouteInfoResponse, BusSimulateRequest, BusSimulateResponse, BusStopSearchItem,
    BusTrafficResponse, BusTrafficSnapshotList,
)
from app.domains.bus.simulator import simulate

logger = logging.getLogger(__name__)


class BusAdapter(DomainAdapter):
    name = "bus"
    title = "버스 배차"
    description = "노선·정류장·시간대별 승객 수 예측과 혼잡 구간 배차간격 권고 (서울 시내버스)"
    predict_schema = BusPredictRequest
    advise_schema = BusAdviseRequest

    def __init__(self):
        super().__init__()
        self.dataset = BusDataset()
        self.forecaster = BusForecaster(self.dataset)
        self.advisor = BusAdvisor(self.knowledge_base, self.forecaster, self.dataset)
        self.p90_path = self.forecaster.model_dir / "p90.json"
        self.p90: dict | None = None      # 승객 수 상한 비율표 (scripts/calibrate_p90.py 결과)

    # ------------------------------------------------
    # 시작: 모델 로드 (합성 데이터 모드에서 모델이 없으면 바로 학습 - 수 초)
    # ------------------------------------------------

    def startup(self) -> None:
        print(f"🚌 버스 도메인 데이터 모드: {self.dataset.mode} ({self.dataset.dir})")
        self.p90 = load_ratios(self.p90_path)
        if self.p90 is None:
            print("ℹ️ 승객 수 상한 비율표가 없습니다. 배차 최적화를 쓰려면 python scripts/calibrate_p90.py 를 실행하세요.")
        if self.forecaster.load():
            return
        if self.dataset.mode == "sample" and self.dataset.exists():
            # 학습(XGBoost)은 torch와 OpenMP 충돌을 피하려고 별도 프로세스에서 실행
            print("ℹ️ 학습된 샘플 모델이 없어 바로 학습합니다.")
            subprocess.run([sys.executable, "scripts/train_bus.py", "--mode", "sample"], check=True)
            self.forecaster.load()
        else:
            print("⚠️ 학습된 모델이 없습니다. python scripts/train_bus.py 실행 후 서버를 다시 시작하세요.")

    def info(self) -> dict:
        out = super().info()
        out["data_mode"] = self.dataset.mode
        out["model_ready"] = self.forecaster.ready()
        return out

    def targets(self) -> list[str]:
        return list(self.dataset.routes)

    def route_names(self) -> list[str]:
        guide = self.guide_engine
        guide._build()
        return list(guide.by_route)

    # ------------------------------------------------
    # 시뮬레이션 (F-12) · 전 노선 최적화 (F-13): API와 챗봇이 같은 메서드를 부름
    # ------------------------------------------------

    def simulate(self, payload: dict) -> dict:
        req = BusSimulateRequest(**payload)
        self._require_model()
        self._check_route(req.route)
        try:
            return simulate(self.advisor, req.route, req.date, req.hour, req.interval)
        except ValueError as e:
            raise HTTPException(422, str(e))

    def optimize(self, payload: dict) -> dict:
        req = BusOptimizeRequest(**payload)
        self._require_model()
        table = self._require_p90()
        try:
            return optimize(self.advisor, table, self.dataset.routes, req.date, req.hours, req.weights.model_dump())
        except ValueError as e:
            raise HTTPException(422, str(e))

    # ------------------------------------------------
    # 길안내 (F-28): 현재 위치·정류장 이름 → 직행·1회 환승 경로
    # ------------------------------------------------

    @cached_property
    def guide_engine(self) -> BusGuide:
        return BusGuide(self.advisor, self.dataset.routes)

    def guide(self, payload: dict) -> dict:
        req = BusGuideRequest(**payload)
        self._require_model()
        # 길은 날짜와 상관없이 같으므로, 요청한 날이 예측 범위 밖이면 범위 안의 가장 가까운 같은 요일로 계산
        latest = dt.date.fromisoformat(self.forecaster.date_range()["max_forecast_date"])
        date = req.date
        for _ in range(GUIDE_DATE_FALLBACK_WEEKS):
            if date <= latest:
                break
            date -= dt.timedelta(days=7)
        try:
            result = self.guide_engine.find(date, req.hour, req.destination, req.origin, req.lat, req.lng)
        except ValueError as e:      # GuideError 포함 (없는 정류장 등)
            raise HTTPException(422, str(e))
        if date != req.date:
            result["requested_date"] = req.date.isoformat()
        return result

    # ------------------------------------------------
    # 노선 기본 정보 (지도 화면의 meta와 챗봇이 같이 씀)
    # ------------------------------------------------

    def _route_row(self, route: str) -> dict:
        info = self.dataset.route_info_for(route, "weekday")
        return {
            "route": route,
            "route_type": info.get("route_type"),
            "start": info.get("start"),
            "end": info.get("end"),
            "company": info.get("company"),
            "authorized_buses": _num(info.get("buses"), 0),
            "interval_weekday": _num(info.get("interval")),
            "min_interval": _num(info.get("min_interval")),
            "max_interval": _num(info.get("max_interval")),
            "run_minutes": _num(info.get("run_minutes"), 0),
            "first_bus": info.get("first_bus"),
            "last_bus": info.get("last_bus"),
        }

    def drift(self, payload: dict) -> dict:
        """예측 오차 점검 결과를 그대로 읽음 (판정을 다시 계산하지 않음). 담당자 결정은 화면(GET /api/bus/drift)에서 봄"""
        limit = max(1, min(int(payload.get("limit") or DRIFT_LIST_LIMIT), LIST_LIMIT_MAX))
        rules = {"mae_ratio": DRIFT_MAE_RATIO, "p90_coverage_min": DRIFT_P90_COVERAGE_MIN, "min_days": DRIFT_MIN_DAYS}
        return {"rules": rules, "items": drift_results.list_checks(limit)}

    def route_info(self, payload: dict, today: dt.date | None = None) -> dict:
        req = BusRouteInfoRequest(**payload)
        if req.route not in self.dataset.routes:
            return self._other_route_info(req.route)
        info = self.dataset.route_info_for(req.route, "weekday")
        stops = (self.dataset.geo(req.route) or {}).get("stops", [])
        # 기점에서 회차 지점까지(한 방향)에서 고르게 뽑음
        turn = next((s["seq"] for s in stops if s.get("is_turn")), len(stops))
        outbound = [s["name"] for s in stops if s["seq"] <= turn]
        step = max(1, (len(outbound) - 1) // max(ROUTE_INFO_KEY_STOPS - 1, 1))
        key_stops = outbound[::step][:ROUTE_INFO_KEY_STOPS - 1] + outbound[-1:] if outbound else []
        return {
            **self._route_row(req.route),
            "run_by_hour": self._run_by_hour(req.route, info, today or dt.date.today()),
            "authorized_estimated": bool(info.get("buses_estimated")),
            "distance_km": _num(info.get("distance_km")),
            "stops_count": len(stops),
            "key_stops": list(dict.fromkeys(key_stops)),
            "predicted": True,
        }

    def _run_by_hour(self, route: str, info: dict, today: dt.date) -> dict | None:
        """평일 출발 시각별 한 바퀴 운행시간: 계획 날짜(date)의 시뮬레이션·최적화가 쓰는 시간대별 표의 값 (PR #45 후속)

        시뮬레이션·최적화와 같은 함수·규칙(기준일 ≤ 날짜 − 21일)으로 읽으므로, 같은 날짜로 시뮬레이션하면 같은 값입니다.
        표가 없거나(커밋 제외라 PC마다 다름) 이 노선 값이 없으면 None. 실측이 없는 시각은 고정값으로 채우지 않고 None.
        """
        if self.dataset.runtime_table is None:
            return None       # 표가 없는 PC: 계획 날짜(예측 범위 계산, 실데이터 0.2초)를 구하지 않음 (PR 리뷰)
        date = self._plan_weekday(today)
        profile = self.dataset.run_profile(route, "weekday", date, info.get("run_minutes")) if date else None
        if profile is None:
            return None
        trips = self._departures(route, date)
        if trips is not None and not any(n > 0 for n in trips):
            return None       # 그날 계획에 이 노선 출발이 하나도 없음(원천 집계 누락일 등): 이 값을 쓰는 계획이 없음 (PR 리뷰)
        # 출발이 있는데 표에 실측이 없어 그날 계획이 노선 기본값을 쓰는 시각. 버스가 없는 시각(새벽)은 넣지 않음 (PR #61 리뷰 LOW 1)
        filled = None if trips is None else [h for h, n in enumerate(trips) if n > 0 and not profile.measured[h]]
        return {"date": f"{date:%Y-%m-%d}", "asof": f"{profile.asof:%Y-%m-%d}", "daytype": "weekday",
                "weeks": BUS_RUNTIME_WEEKS,
                "minutes": [m if ok else None for m, ok in zip(profile.minutes, profile.measured)],
                "filled_hours": filled}

    def _departures(self, route: str, date: dt.date) -> list[float] | None:
        """그날 계획의 시각별 기점 출발 횟수 (시뮬레이션·최적화와 같은 departures_by_hour). 그날 계획을 읽지 못하면 None"""
        try:
            return departures_by_hour(self.advisor.analyze_day(route, pd.Timestamp(date)))
        except ValueError as e:     # 그날 계획을 읽지 못함(예측 범위 밖·자료 없음). 다른 오류는 숨기지 않음 (PR #66 리뷰 LOW 2)
            logger.warning("%s번 %s 운행횟수를 읽지 못해 출발 여부를 모름: %s", route, date, e)
            return None

    def _plan_weekday(self, today: dt.date) -> dt.date | None:
        """노선 정보가 시간대별 한 바퀴를 읽을 계획 날짜: 오늘과 예측 범위 끝 중 이른 날부터 거슬러 올라간 가장 가까운 평일

        노선 정보에는 날짜가 없어 이 날짜를 씁니다. 예측 범위 밖의 날짜는 시뮬레이션·최적화를 돌릴 수 없으므로
        범위 안으로 당기고(길안내와 같은 이유), 공휴일과 달력에 없는 날(원천 파일에 없는 날)은 건너뜁니다.
        예측 모델이 없어 계획을 돌릴 수 없거나, 거슬러 올라가도 평일이 없으면 None (→ 시간대별 값을 주지 않음).
        """
        if not self.forecaster.ready():
            return None
        dates = self.forecaster.date_range()
        last = min(today, dt.date.fromisoformat(dates["max_forecast_date"]))
        missing = set(dates["missing_dates"])
        for back in range(ROUTE_INFO_PLAN_LOOKBACK_DAYS):
            day = last - dt.timedelta(days=back)
            if daytype_of(pd.Timestamp(day)) == "weekday" and f"{day:%Y-%m-%d}" not in missing:
                return day
        return None

    def _other_route_info(self, route: str) -> dict:
        """승객을 예측하지 않는 노선: 전체 노선 정류장 파일과 노선 기본정보에 있는 값만"""
        guide = self.guide_engine
        guide._build()
        line, meta = guide.by_route.get(route, []), guide.route_meta.get(route, {})
        if not line and not meta:
            raise HTTPException(404, f"{route}번 노선 정보가 없습니다. 서울 버스 노선번호를 확인해 주세요.")
        # 노선 기본정보에 비어 있는 칸(NaN)이 있음 (심야 노선의 유형 등) → None으로
        text = lambda key: None if meta.get(key) is None or pd.isna(meta.get(key)) or not str(meta.get(key)).strip() else str(meta.get(key))
        outbound = [s["name"] for s in line[: max(len(line) // 2, 1)]]      # 앞쪽 절반 = 한 방향
        step = max(1, (len(outbound) - 1) // max(ROUTE_INFO_KEY_STOPS - 1, 1))
        key_stops = outbound[::step][:ROUTE_INFO_KEY_STOPS - 1] + outbound[-1:] if outbound else []
        return {
            "route": route, "route_type": text("route_type"), "company": text("company"),
            "start": text("start"), "end": text("end"),
            "first_bus": text("first_bus"), "last_bus": text("last_bus"),
            "interval_weekday": _num(meta.get("interval")), "min_interval": None, "max_interval": None,
            "run_minutes": _num(meta.get("run_minutes"), 0), "run_by_hour": None,
            "authorized_buses": None, "authorized_estimated": False,
            "distance_km": None, "stops_count": len(line), "key_stops": list(dict.fromkeys(key_stops)), "predicted": False,
        }

    def _require_model(self):
        if not self.forecaster.ready():
            raise HTTPException(503, "버스 예측 모델이 준비되지 않았습니다. python scripts/train_bus.py 를 먼저 실행하세요.")

    def _require_p90(self) -> dict:
        if self.p90 is None:
            self.p90 = load_ratios(self.p90_path)     # 서버를 띄운 뒤에 만들었을 수 있음
        if self.p90 is None:
            raise HTTPException(503, "승객 수 상한 비율표가 없습니다. python scripts/calibrate_p90.py 를 먼저 실행하세요.")
        return self.p90

    def _check_route(self, route: str):
        if route not in self.dataset.routes:
            raise HTTPException(404, f"지원하지 않는 노선입니다: {route} (가능: {', '.join(self.dataset.routes)})")

    # ==================================================
    # 1. 예측
    # ==================================================

    def predict(self, payload: dict) -> dict:
        req = BusPredictRequest(**payload)
        self._require_model()
        self._check_route(req.route)
        try:
            day = self.advisor.analyze_day(req.route, req.date)
        except ValueError as e:
            raise HTTPException(422, str(e))

        hourly = [
            {"hour": int(r.hour), "pred": _num(r.pred, 0), "baseline": _num(r.baseline, 0),
             "actual": _num(r.actual, 0), "trips": _num(r.trips, 1)}
            for r in day["hourly"].itertuples()
        ]
        h = day["hourly"]
        out = {
            "domain": "bus",
            "route": req.route,
            "date": f"{day['date']:%Y-%m-%d}",
            "daytype": day["daytype"],
            "is_forecast": day["is_future"],
            "model_version": self.forecaster.model_version,
            "summary": {
                "pred_total": _num(h["pred"].sum(), 0),
                "baseline_total": _num(h["baseline"].sum(min_count=1), 0),
                "actual_total": _num(h["actual"].sum(min_count=1), 0),
            },
            "hourly": hourly,
            "metrics": self.forecaster.metrics().get("by_route", {}).get(req.route),
        }

        if req.hour is not None:
            frame = day["frame"]
            fh = frame[frame["hour"] == req.hour].sort_values("stop_seq")
            names = self.advisor.stop_names(req.route)
            out["hour"] = req.hour
            # 이 시간대 가장 붐비는 구간의 혼잡도 (챗봇·화면이 승차 예측과 함께 보여 줌)
            hrow = day["hourly"][day["hourly"]["hour"] == req.hour]
            c = hrow["max_congestion"].iloc[0] if not hrow.empty else None
            has_c = c is not None and pd.notna(c)
            out["congestion"] = {"ratio": _num(c, 3) if has_c else None, "level": congestion_level(c) if has_c else None}
            out["stops"] = [
                {"seq": int(r.stop_seq), "stop_id": r.stop_id,
                 "name": names.get((r.stop_id, int(r.stop_seq)), {}).get("name", r.stop_id),
                 "pred": _num(r.pred), "baseline": _num(r.baseline), "actual": _num(r.boarding), "trips": _num(r.trips, 0)}
                for r in fh.itertuples()
            ]
        return out

    # ==================================================
    # 2. 권고
    # ==================================================

    def advise(self, payload: dict, llm: str, embedding: str, use_llm: bool) -> dict:
        req = BusAdviseRequest(**payload)
        self._require_model()
        self._check_route(req.route)
        try:
            result = self.advisor.advise(req.route, req.date, req.hour, llm=llm, embedding=embedding, use_llm=use_llm)
        except ValueError as e:
            raise HTTPException(422, str(e))
        result["domain"] = "bus"
        return result

    def review_history(self, advice: dict, items: list[dict]) -> dict | None:
        """지난 검토 이력 → 다음 권고 카드 (점검표 #9). 같은 요일유형만 남기고, 실측이 있는 날은 실제 최대 혼잡도를 붙임"""
        if advice.get("status", "ok") != "ok" or "recommendation" not in advice:
            return None
        daytype, day = advice.get("daytype"), pd.Timestamp(advice["date"])
        # 같은 요일유형, 그리고 권고 날짜 이전(같은 날 앞서 검토한 것 포함)만. 시연에서 날짜를 앞으로 돌려 권고를 내도
        # 그보다 뒤 날짜의 검토·실측이 "지난 이력"으로 섞이지 않게 함 (2026-12-04 재점검)
        # DB는 날짜까지만 걸러 넉넉히 줌. 최근 PAST_REVIEW_LIMIT건으로 자르는 것은 요일유형까지 거른 뒤(summarize 첫 줄)
        # (거르기 전에 자르면 다른 요일유형 검토에 밀려 이력이 사라짐, #62 리뷰 LOW)
        same = [it for it in items
                if pd.Timestamp(it["date"]) <= day and daytype_of(pd.Timestamp(it["date"])) == daytype]
        if not same:
            return None

        def actual_at(date: str, hour: int) -> float | None:
            try:
                value = self.advisor.hour_state(advice["route"], pd.Timestamp(date), hour)["segments"]["congestion_actual"].max()
            except (ValueError, KeyError):
                return None                       # 예측 범위 밖·운행 없음
            return None if pd.isna(value) else float(value)

        return review_history.summarize(advice["recommendation"]["action"], same, actual_at)

    # ------------------------------------------------
    # 실시간 사고·정체 알림 (이슈 #42 방법 2, Task P-9). 배차는 바꾸지 않음
    # ------------------------------------------------

    @cached_property
    def traffic(self) -> TrafficAlerts:
        return TrafficAlerts(self.dataset.dir / TOPIS_DIR, self.dataset.geo, self._traffic_plan)

    def _traffic_plan(self, route: str, date, hour: int) -> dict | None:
        """인가대수 경고에 쓸 그날 운행횟수(24칸)·평소 한 바퀴(24칸)·인가대수. 운행시간을 모르면 None"""
        daytype = daytype_of(pd.Timestamp(date))
        info = self.dataset.route_info_for(route, daytype)
        fixed = info.get("run_minutes")
        if fixed is None or pd.isna(fixed) or float(fixed) <= 0:
            return None
        profile = self.dataset.run_profile(route, daytype, date, fixed)
        run = profile.minutes if profile else int(round(float(fixed)))
        if profile is None:
            run_basis = "한 바퀴는 노선 기본정보 고정 운행시간"
        elif profile.measured[hour]:
            run_basis = f"한 바퀴는 {profile.asof:%m/%d} 기준 시간대별 운행시간 표"
        else:   # 표의 빈 칸을 고정값으로 채운 시간대 → 실측이라고 쓰지 않음 (PR #45 리뷰)
            run_basis = f"한 바퀴는 노선 기본정보 고정 운행시간 ({profile.asof:%m/%d} 표에 이 시간대 실측 없음)"
        # 그날 계획 → 없으면(예측 범위 밖 등) 같은 요일의 가장 가까운 앞 날짜 → 그래도 없으면 기본 배차간격으로 어림
        trips = None
        for weeks in range(GUIDE_DATE_FALLBACK_WEEKS + 1):
            day = pd.Timestamp(date) - pd.Timedelta(weeks=weeks)
            try:
                trips = departures_by_hour(self.advisor.analyze_day(route, day))
            except Exception as e:      # 자료·모델이 없으면 다음 후보
                logger.debug("%s번 %s 운행횟수를 읽지 못함: %s", route, day.date(), e)
                continue
            trips_basis = ("운행횟수는 그날 계획(예측 화면과 같은 값)" if weeks == 0
                           else f"운행횟수는 같은 요일 {day:%m/%d} 계획 (그날은 예측 범위 밖)")
            break
        if trips is None:
            interval = float(info.get("interval") or 0)
            if interval <= 0:
                return None
            trips = [60.0 / interval] * 24
            trips_basis = f"운행횟수는 노선 기본정보 배차간격 {interval:g}분으로 어림"
        return plan_from(trips, run, info.get("buses"), f"{trips_basis} · {run_basis}")

    def traffic_alerts(self, mode: str = "live", routes: list[str] | None = None, snapshot: str | None = None) -> dict:
        routes = routes or list(self.dataset.routes)
        for route in routes:
            self._check_route(route)
        if mode == "replay":
            result = self.traffic.replay(routes, snapshot)
            if result is None:
                raise HTTPException(404, f"받아 둔 기록이 없습니다: {snapshot}" if snapshot
                                    else "받아 둔 기록이 없습니다. 실시간으로 한 번 받거나 scripts/record_topis.sh를 실행하세요")
            return result
        try:
            return self.traffic.live(routes)
        except TopisError as e:
            raise HTTPException(503, e.detail)

    # ==================================================
    # 3. 지도 대시보드용 부가 API
    # ==================================================

    def router(self) -> APIRouter:
        r = APIRouter(prefix="/api/bus", tags=["버스 지도·차트"])

        documents = Documents(self.knowledge_base.docs_dir)

        @r.get("/documents", response_model=DocumentList, summary="법규 문서 목록")
        def list_documents(role: DocumentRole = "citizen",
                           limit: int = Query(DOCUMENT_LIST_LIMIT, ge=1, le=DOCUMENT_LIST_MAX_LIMIT)):
            return documents.list(role, limit)

        @r.post("/documents", response_model=DocumentInfo, status_code=201, summary="법규 문서 추가")
        def create_document(file: UploadFile = File(...), title: str = Form(...),
                            type: str = Form(...), grade: str = Form(...), role: DocumentRole = "citizen"):
            require_document_admin(role)
            try:
                fields = DocumentFields(title=title, type=type, grade=grade)
            except ValidationError as exc:
                raise HTTPException(422, "제목, 종류, 등급을 확인해 주세요.") from exc
            return documents.create(file.filename or "", fields, file.file.read(MAX_DOCUMENT_BYTES + 1))

        @r.put("/documents/{file}", response_model=DocumentInfo, summary="법규 문서 수정")
        def update_document(file: str, fields: DocumentUpdate, role: DocumentRole = "citizen"):
            require_document_admin(role)
            return documents.update(file, fields)

        @r.delete("/documents/{file}", status_code=204, response_class=Response, summary="법규 문서 삭제")
        def delete_document(file: str, role: DocumentRole = "citizen"):
            require_document_admin(role)
            documents.delete(file)

        @r.get("/meta", summary="데이터 기간·노선·평가 지표")
        def meta():
            self._require_model()
            routes = [self._route_row(route) for route in self.dataset.routes]
            return {
                "data_mode": self.dataset.mode,
                "model_version": self.forecaster.model_version,
                "dates": self.forecaster.date_range(),
                "routes": routes,
                "metrics": self.forecaster.metrics(),
            }

        @r.get("/routes/{route}/geometry", summary="노선 경로·정류소·구간 좌표")
        def geometry(route: str):
            self._check_route(route)
            geo = self.dataset.geo(route)
            if geo is None:
                raise HTTPException(404, f"{route}번 좌표가 없습니다. python scripts/fetch_route_geo.py 실행 필요")
            return geo

        @r.get("/routes/{route}/timeseries", summary="24시간 실제·예측·베이스라인")
        def timeseries(route: str, date: dt.date = Query(...)):
            self._require_model()
            self._check_route(route)
            try:
                day = self.advisor.analyze_day(route, date)
                runs = self.advisor.runtime_by_hour(route, date)
            except ValueError as e:
                raise HTTPException(422, str(e))
            return {
                "route": route,
                "date": f"{day['date']:%Y-%m-%d}",
                "daytype": day["daytype"],
                "is_forecast": day["is_future"],
                "hours": [
                    {"hour": int(r.hour), "actual": _num(r.actual, 0), "pred": _num(r.pred, 0),
                     "baseline": _num(r.baseline, 0), "trips": _num(r.trips, 1),
                     "max_congestion": _num(r.max_congestion, 3),
                     "level": congestion_level(r.max_congestion) if pd.notna(r.max_congestion) else None,
                     # 그 시각 출발 버스의 한 바퀴 운행시간 (시뮬레이션·최적화와 같은 값, 점검 2026-12-04)
                     "run": runs[int(r.hour)]}
                    for r in day["hourly"].itertuples()
                ],
            }

        @r.get("/routes/{route}/stops", summary="시간대 정류장별 승차·구간 혼잡도")
        def stops(route: str, date: dt.date = Query(...), hour: int = Query(..., ge=0, le=23)):
            self._require_model()
            self._check_route(route)
            try:
                day = self.advisor.analyze_day(route, date)
            except ValueError as e:
                raise HTTPException(422, str(e))
            names = self.advisor.stop_names(route)
            seg = day["segments"][day["segments"]["hour"] == hour].set_index(["stop_id", "stop_seq"])
            fh = day["frame"][day["frame"]["hour"] == hour].sort_values("stop_seq")
            rows = []
            for r in fh.itertuples():
                key = (r.stop_id, int(r.stop_seq))
                c = seg["congestion"].get(key) if key in seg.index else None
                geo_stop = names.get(key, {})
                rows.append({
                    "seq": int(r.stop_seq), "stop_id": r.stop_id, "name": geo_stop.get("name", r.stop_id),
                    "direction": geo_stop.get("direction"), "is_turn": bool(geo_stop.get("is_turn")),
                    "pred": _num(r.pred), "actual": _num(r.boarding), "baseline": _num(r.baseline),
                    "congestion": _num(c, 3), "level": congestion_level(c) if c is not None and pd.notna(c) else None,
                })
            return {"route": route, "date": f"{day['date']:%Y-%m-%d}", "hour": hour, "stops": rows}

        @r.post("/advise/all", summary="선택 시간대 전체 노선 배차 권고 (needs_review)")
        async def advise_all(req: BusAdviseAllRequest):
            self._require_model()
            items = await run_in_threadpool(
                self.advisor.advise_all, self.dataset.routes, req.date, req.hour, req.llm, req.embedding, req.use_llm,
            )
            for item in items:
                if item.get("status") == "ok":
                    item["domain"] = "bus"
                    item["past_reviews"] = await past_reviews_for(self, "bus", item)    # 점검표 #9
                    item["advisory_id"] = await repo.save_advisory("bus", item, req.llm)
                    item["db_saved"] = item["advisory_id"] is not None
            ok = [i for i in items if i.get("status") == "ok"]
            summary = {a: sum(1 for i in ok if i["recommendation"]["action"] == a)
                       for a in ("increase", "increase_limited", "decrease", "keep")}
            # 권고 이력에는 '이 시간대 전체 노선 권고' 1건으로 묶어서 표시
            ids = [i["advisory_id"] for i in ok if i.get("advisory_id")]
            batch_id = await repo.save_batch("bus", f"{req.date:%Y-%m-%d}", req.hour, req.llm, summary, ids) if ids else None
            return {"batch_id": batch_id, "date": f"{req.date:%Y-%m-%d}", "hour": req.hour, "summary": summary, "items": items}

        @r.post("/simulate", response_model=BusSimulateResponse, summary="배차간격 변경 시뮬레이션 (needs_review)")
        def simulate_interval(req: BusSimulateRequest):
            return self.simulate(req.model_dump())

        @r.post("/optimize", response_model=BusOptimizeResponse, summary="전 노선 배차 최적화 (needs_review)")
        async def optimize_dispatch(req: BusOptimizeRequest):
            # 풀이가 수 초 걸려 다른 요청을 막지 않게 스레드에서 돌림. 저장 실패는 결과를 막지 않음 (db_saved: false)
            result = await run_in_threadpool(self.optimize, req.model_dump())
            run_id = await repo.save_optimization_run("bus", result, req.hours)
            return {**result, "run_id": run_id, "db_saved": run_id is not None}

        @r.get("/backtest", response_model=BusBacktestResponse, summary="배차 방식 성능 비교 (F-14 결과 파일)")
        def backtest():
            try:
                return backtest_summary()
            except FileNotFoundError:
                raise HTTPException(404, "성능 비교 결과가 없습니다. 실데이터로 python scripts/backtest.py를 먼저 실행하세요")
            except ValueError as e:
                raise HTTPException(500, str(e))

        @r.get("/optimize/runs", response_model=BusOptimizeRunList, summary="최적화 실행 이력 (최근부터)")
        async def optimize_runs(limit: int = Query(OPTIMIZE_RUNS_LIMIT, ge=1, le=LIST_LIMIT_MAX)):
            try:
                items = await repo.list_optimization_runs("bus", limit)
            except Exception as e:      # 서버가 뜬 뒤에 DB가 꺼진 경우 (시작할 때 꺼져 있었으면 빈 목록)
                logger.warning("최적화 이력 조회 실패: %s", e)
                raise HTTPException(503, "DB에 연결할 수 없어 실행 기록을 불러오지 못했습니다")
            return {"db": db.state, "items": items}

        @r.get("/drift", response_model=BusDriftList, summary="예측 오차 점검과 재학습 권고 (요청 R-3, 최근 기간부터)")
        async def drift_checks(limit: int = Query(DRIFT_LIST_LIMIT, ge=1, le=LIST_LIMIT_MAX)):
            items = drift_results.list_checks(limit)
            try:
                reviews = await repo.get_retrain_reviews("bus", [item["id"] for item in items])
            except Exception as e:      # 서버가 뜬 뒤에 DB가 꺼진 경우: 판정은 보여 주고 결정만 비움
                logger.warning("재학습 결정 조회 실패: %s", e)
                reviews = {}
            rules = {"mae_ratio": DRIFT_MAE_RATIO, "p90_coverage_min": DRIFT_P90_COVERAGE_MIN, "min_days": DRIFT_MIN_DAYS}
            return {"db": db.state, "rules": rules,
                    "items": [{**item, "review": reviews.get(item["id"])} for item in items]}

        @r.post("/drift/{check_id}/review", response_model=BusDriftCheck, summary="재학습 권고에 대한 담당자 결정 (승인·보류·반려)")
        async def review_drift(check_id: str, req: BusDriftReviewRequest):
            item = drift_results.load_check(check_id)
            if item is None:
                raise HTTPException(404, f"점검 결과가 없습니다: {check_id}")
            if not item.get("recommend"):
                # 화면도 재학습 권고일 때만 결정 버튼을 보여 줌. '그대로'·'판정 보류'에 승인이 남으면 이력이 헷갈림
                raise HTTPException(409, f"재학습 권고가 아닌 점검({item['verdict']})에는 결정을 남기지 않습니다: {check_id}")
            try:
                review = await repo.save_retrain_review("bus", check_id, item["verdict"], req.status, req.reviewer, req.note)
            except Exception as e:
                logger.warning("재학습 결정 저장 실패: %s", e)
                review = None
            if review is None:
                raise HTTPException(503, "DB에 연결할 수 없어 결정을 남기지 못했습니다. MariaDB를 켠 뒤 다시 시도하세요")
            return {**item, "review": review}

        @r.get("/overview", summary="전체 노선 구간별 혼잡도 (지도)")
        def overview(date: dt.date = Query(...), hour: int = Query(..., ge=0, le=23)):
            self._require_model()
            try:
                return {"date": f"{date:%Y-%m-%d}", **self.advisor.overview(self.dataset.routes, date, hour)}
            except ValueError as e:
                raise HTTPException(422, str(e))

        @r.get("/stops/search", response_model=list[BusStopSearchItem], summary="정류장 이름 검색 (길안내 입력용)")
        def stop_search(q: str = Query(..., min_length=1, max_length=50), limit: int = Query(10, ge=1, le=GUIDE_SEARCH_LIMIT_MAX)):
            return self.guide_engine.search(q, limit)

        @r.get("/routes/{route}/info", response_model=BusRouteInfoResponse, summary="노선 기본 정보 (기점·종점·첫차·막차·배차간격·주요 정류장)")
        def route_info_api(route: str):
            return self.route_info({"route": route})

        @r.post("/guide", response_model=BusGuideResponse, summary="버스 길안내 (직행·1회 환승, 혼잡도 반영)")
        def guide_route(req: BusGuideRequest):
            return self.guide(req.model_dump())

        @r.get("/traffic/alerts", response_model=BusTrafficResponse,
               summary="실시간 사고·정체 알림 (TOPIS, needs_review). 배차는 바꾸지 않음")
        def traffic_alerts(mode: Literal["live", "replay"] = "live",
                           routes: str | None = Query(None, max_length=200, description="쉼표로 구분 (없으면 전체 노선)"),
                           snapshot: str | None = Query(None, max_length=20, description="replay일 때 기록 이름 (없으면 가장 최근)")):
            names = [x.strip() for x in routes.split(",") if x.strip()] if routes else None
            return self.traffic_alerts(mode, names, snapshot)

        @r.get("/traffic/snapshots", response_model=BusTrafficSnapshotList, summary="받아 둔 실시간 기록 (최근부터)")
        def traffic_snapshots(limit: int = Query(TOPIS_SNAPSHOT_LIMIT, ge=1, le=LIST_LIMIT_MAX)):
            return {"items": list_snapshots(self.traffic.snapshot_dir, limit)}

        return r
