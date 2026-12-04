# ==================================================
# 버스 도메인 데이터 로드
# ==================================================
# 실데이터(data/interim)와 합성 데이터(data/sample)는 같은 스키마입니다.
#
#   boarding.parquet  OA-21219 정류장별 승차 승객수 (wide: 승차_승객_수_00시 ~ 23시)
#   *_history.parquet 같은 형식의 과거 1년치 (작년 같은 주 피처용, 없어도 동작)
#   dispatch.parquet  OA-21220 정류장별 운행횟수   (wide: 버스운행횟수_00시 ~ 23시)
#   section.parquet   OA-21218 구간별 재차인원     (wide: 재차인원합_0시 ~ 23시)
#   weather.parquet   기상청 ASOS 서울(108) 시간자료
#   geo/<노선>.json   노선 경로·정류소 좌표 (scripts/fetch_route_geo.py)
#   route_info        노선 기본정보 (배차간격, 최소/최대 배차, 운행시간)
#   runtime_table.parquet 기준일별 시간대별 한 바퀴 운행시간 (scripts/build_runtime_table.py, 없어도 동작)
#
# wide 형식을 (날짜, 노선, 정류장, 시간) long 형식으로 바꿔 모델 입력으로 씁니다.
# 원본에서 빈칸은 "그 시간대 0명"이고, 파일에 날짜 자체가 없으면 결측입니다.

import json
import logging
from functools import cached_property
from pathlib import Path
from typing import NamedTuple

import numpy as np
import pandas as pd

from app.config import (
    BUS_FLEET_OVERRIDES, BUS_ROUTES, BUS_RUNTIME_TABLE, BUS_SAMPLE_ROUTES, INTERIM_DIR, RAW_DIR, SAMPLE_DIR,
    resolve_data_mode,
)
from app.domains.bus import runtime

logger = logging.getLogger(__name__)

ROUTE_INFO_XLSX = RAW_DIR / "서울시버스노선기본정보(20260902).xlsx"
DAYTYPE_SHEETS = {"weekday": "평일공동배차", "saturday": "토요일공동배차", "holiday": "공휴일공동배차"}

HOURS = list(range(24))


def wide_to_long(df: pd.DataFrame, columns: list[str], id_cols: dict[str, str], value_name: str) -> pd.DataFrame:
    """시간대 컬럼 24개를 (…, hour, value) long 형식으로 변환합니다. (melt보다 빠른 numpy 방식)"""
    n = len(df)
    values = df[columns].to_numpy(dtype="float32")
    out = {new: np.repeat(df[old].to_numpy(), 24) for old, new in id_cols.items()}
    out["hour"] = np.tile(np.arange(24, dtype="int8"), n)
    out[value_name] = np.nan_to_num(values, nan=0.0).ravel()   # 빈칸 = 0명/0회
    return pd.DataFrame(out)


class RunProfile(NamedTuple):
    """한 날짜·노선·요일유형에 쓸 기점 출발 시각별 한 바퀴 운행시간"""
    minutes: list[int]          # 24칸 (분)
    asof: pd.Timestamp          # 쓴 표의 기준일 (≤ 날짜 − 21일)
    measured: list[bool]        # 칸마다 True = 표의 실측 중앙값, False = 표에 칸이 없어 노선 기본정보 고정값으로 채움


class BusDataset:
    def __init__(self, mode: str | None = None):
        self.mode = mode or resolve_data_mode()
        self.dir: Path = INTERIM_DIR if self.mode == "real" else SAMPLE_DIR
        self.routes = BUS_ROUTES if self.mode == "real" else BUS_SAMPLE_ROUTES
        self._run_profiles: dict[tuple, RunProfile | None] = {}

    def exists(self) -> bool:
        return all((self.dir / f).exists() for f in ["boarding.parquet", "dispatch.parquet", "weather.parquet"])

    # ------------------------------------------------
    # 1. 승차 / 운행횟수 → long
    # ------------------------------------------------

    def read_with_history(self, name: str) -> pd.DataFrame:
        """최근 1년 파일 + (있으면) 과거 1년 파일(<name>_history.parquet, 작년 같은 주 비교용)"""
        frames = [self.dir / f"{name}_history.parquet", self.dir / f"{name}.parquet"]
        df = pd.concat([pd.read_parquet(p) for p in frames if p.exists()], ignore_index=True)
        return df.drop_duplicates(["기준_날짜", "노선명", "정류장_ID", "정류장_순서"], keep="last")

    def load_long(self) -> pd.DataFrame:
        b = self.read_with_history("boarding")
        d = self.read_with_history("dispatch")
        ids = {"기준_날짜": "date", "노선명": "route", "정류장_ID": "stop_id", "정류장_순서": "stop_seq"}

        bl = wide_to_long(b, [f"승차_승객_수_{h:02d}시" for h in HOURS], ids, "boarding")
        dl = wide_to_long(d, [f"버스운행횟수_{h:02d}시" for h in HOURS], ids, "trips")

        keys = ["date", "route", "stop_id", "stop_seq", "hour"]
        df = bl.merge(dl, on=keys, how="outer")
        df["date"] = pd.to_datetime(df["date"], format="%Y%m%d")
        df["stop_seq"] = df["stop_seq"].astype(int)
        df["route"] = df["route"].astype(str)

        # 승차 데이터가 없는 날짜(원천 결측)는 정답이 없으므로 boarding=NaN 유지
        # 운행 데이터가 없는 날짜는 trips=NaN (XGBoost가 결측으로 처리)
        has_boarding = set(b["기준_날짜"].unique())
        has_dispatch = set(d["기준_날짜"].unique())
        date_str = df["date"].dt.strftime("%Y%m%d")
        df.loc[~date_str.isin(has_boarding), "boarding"] = np.nan
        df.loc[~date_str.isin(has_dispatch), "trips"] = np.nan

        # 행은 있지만 값이 통째로 빈 날(집계 누락)·운행 중단일은 0명이 아니라 결측으로 처리
        self.anomalies = self.find_anomalies(b, d)
        key = df["date"].dt.strftime("%Y%m%d") + "|" + df["route"]
        for reason, col in [("승차 집계 누락", "boarding"), ("운행 중단(파업 등 추정)", "boarding"), ("운행 집계 누락", "trips")]:
            bad = self.anomalies[self.anomalies["reason"] == reason]
            df.loc[key.isin(bad["date"] + "|" + bad["route"]), col] = np.nan

        # 운행도 승차도 없는 시간대(심야 등)는 예측 대상이 아니므로 제외
        df = df[(df["trips"].fillna(0) > 0) | (df["boarding"].fillna(0) > 0)]
        return df.sort_values(keys).reset_index(drop=True)

    @staticmethod
    def find_anomalies(b: pd.DataFrame, d: pd.DataFrame) -> pd.DataFrame:
        """노선·날짜 단위 원천 데이터 이상 탐지 (학습·평가·베이스라인에서 제외)

        - 승차 집계 누락 : 승차 행은 있는데 24시간 값이 모두 빈칸, 버스는 정상 운행
                           (예: 2026-09-29, 10-01 — 원래 빈칸=0명 규칙을 적용하면 하루 승객 0명으로 학습됨)
        - 운행 집계 누락 : 운행횟수 행은 있는데 값이 모두 빈칸
        - 운행 중단      : 운행횟수 또는 승차가 같은 요일 중앙값의 20%·10% 미만 (예: 2026-01-13~14, 파업 추정)
                           (추석 연휴 최저치가 평소의 약 29%라 공휴일은 걸리지 않음)
        """
        hb = [f"승차_승객_수_{h:02d}시" for h in HOURS]
        hd = [f"버스운행횟수_{h:02d}시" for h in HOURS]
        keys = ["기준_날짜", "노선명"]
        bs = (b.assign(b_filled=b[hb].notna().sum(axis=1), riders=b[hb].sum(axis=1))
              .groupby(keys)[["b_filled", "riders"]].sum())
        ds = (d.assign(d_filled=d[hd].notna().sum(axis=1), trips=d[hd].sum(axis=1))
              .groupby(keys)[["d_filled", "trips"]].sum())
        x = ds.join(bs, how="outer").reset_index()
        x["dow"] = pd.to_datetime(x["기준_날짜"], format="%Y%m%d").dt.day_of_week
        normal = x[x["trips"] > 0].groupby(["노선명", "dow"])["trips"].median().rename("trips_median")
        riders = x[x["riders"] > 0].groupby(["노선명", "dow"])["riders"].median().rename("riders_median")
        x = x.join(normal, on=["노선명", "dow"]).join(riders, on=["노선명", "dow"])

        stopped = ((x["d_filled"] > 0) & (x["trips"] < 0.2 * x["trips_median"])) | \
                  ((x["b_filled"] > 0) & (x["riders"] < 0.1 * x["riders_median"]))
        rules = [
            ("운행 중단(파업 등 추정)", stopped),
            ("승차 집계 누락", (x["b_filled"] == 0) & ~stopped),
            ("운행 집계 누락", (x["d_filled"] == 0) & ~stopped),
        ]
        out = [pd.DataFrame({"date": x.loc[m, "기준_날짜"], "route": x.loc[m, "노선명"], "reason": r}) for r, m in rules]
        return pd.concat(out, ignore_index=True).astype(str)

    # ------------------------------------------------
    # 2. 구간 재차인원 → long
    # ------------------------------------------------

    @cached_property
    def section_long(self) -> pd.DataFrame:
        """구간 재차인원 (서버에서 실제 혼잡도를 볼 때 여러 번 쓰므로 한 번만 읽음). 파일이 없으면 빈 표"""
        if not (self.dir / "section.parquet").exists():
            return pd.DataFrame(columns=["date", "route", "stop_id", "to_stop_id", "stop_seq", "hour", "onboard"])
        return self.load_section_long()

    def load_section_long(self) -> pd.DataFrame:
        s = pd.read_parquet(self.dir / "section.parquet")
        ids = {"기준_날짜": "date", "노선명": "route", "출발_정류장_ID": "stop_id",
               "도착_정류장_ID": "to_stop_id", "정류장_순서": "stop_seq"}
        sl = wide_to_long(s, [f"재차인원합_{h}시" for h in HOURS], ids, "onboard")
        sl["date"] = pd.to_datetime(sl["date"], format="%Y%m%d")
        sl["stop_seq"] = sl["stop_seq"].astype(int)
        return sl

    # ------------------------------------------------
    # 3. 날씨 / 좌표 / 노선 기본정보
    # ------------------------------------------------

    @cached_property
    def weather(self) -> pd.DataFrame:
        w = pd.read_parquet(self.dir / "weather.parquet")
        w["date"] = w["datetime"].dt.normalize()
        w["hour"] = w["datetime"].dt.hour.astype("int8")
        return w[["date", "hour", "temp", "precip", "humidity"]]

    def geo(self, route: str) -> dict | None:
        path = self.dir / "geo" / f"{route}.json"
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None

    @cached_property
    def route_info(self) -> pd.DataFrame:
        """노선 × 요일유형별 기본 배차 정보 (분 단위)"""
        sample_path = self.dir / "route_info.parquet"
        if sample_path.exists():
            return pd.read_parquet(sample_path)

        frames = []
        for daytype, sheet in DAYTYPE_SHEETS.items():
            x = pd.read_excel(ROUTE_INFO_XLSX, sheet_name=sheet, dtype={"노선번호": str})
            x = x[x["노선번호"].isin(self.routes)]
            frames.append(pd.DataFrame({
                "route": x["노선번호"],
                "daytype": daytype,
                "company": x["업체명"],
                "route_type": x["유형"],
                "start": x["기점명"],
                "end": x["종점명"],
                "buses": x["인가대수"],
                "interval": x["배차간격"].astype(float),
                "distance_km": x["거리"],
                "run_minutes": x["운행시간"],
                "min_interval": x["최소배차"].astype(float),
                "max_interval": x["최대배차"].astype(float),
                "first_bus": x["첫차시간"],
                "last_bus": x["막차시간"],
            }))
        info = pd.concat(frames, ignore_index=True)
        # 인가대수가 비어 있으면 따로 확인한 값(BUS_FLEET_OVERRIDES), 그것도 없으면 왕복 운행시간 ÷ 배차간격으로 추정
        info["buses_estimated"] = info["buses"].isna()
        info["buses"] = info["buses"].fillna(info["route"].map(BUS_FLEET_OVERRIDES))
        info["buses"] = info["buses"].fillna(np.ceil(info["run_minutes"] / info["interval"]))
        return info

    def route_info_for(self, route: str, daytype: str) -> dict:
        info = self.route_info
        row = info[(info["route"] == route) & (info["daytype"] == daytype)]
        if row.empty:
            row = info[info["route"] == route]
        return row.iloc[0].to_dict() if not row.empty else {}

    # ------------------------------------------------
    # 4. 시간대별 한 바퀴 운행시간 (이슈 #42)
    # ------------------------------------------------

    @cached_property
    def runtime_table(self) -> pd.DataFrame | None:
        """기준일별 시간대별 운행시간 표. 파일이 없거나 읽지 못하면 None (→ 고정 운행시간)"""
        path = self.dir / BUS_RUNTIME_TABLE
        if not path.exists():
            return None
        try:
            table = pd.read_parquet(path)
            table["asof"] = pd.to_datetime(table["asof"])
            return table
        except Exception as e:
            logger.warning("운행시간 표를 읽지 못했습니다 (%s): %s", path, e)
            return None

    def disable_runtime_table(self) -> None:
        """운행시간 표를 쓰지 않음 → 모든 계획·채점이 노선 기본정보 고정 운행시간 (backtest --fixed-runtime 비교용)"""
        self.__dict__["runtime_table"] = None
        self._run_profiles.clear()

    def run_profile(self, route: str, daytype: str, date, fixed) -> RunProfile | None:
        """date의 계획에 쓸 기점 출발 시각별 한 바퀴 운행시간(분, 24칸)과 그 표의 기준일, 칸별 실측 여부

        기준일 ≤ date − 21일인 표만 씁니다(예측 시점 규칙). 빈 칸은 fixed(노선 기본정보 운행시간)로 채우고
        measured에 False로 표시합니다 (근거 문장·응답에서 실측이라고 쓰지 않게).
        표·맞는 기준일·그 노선의 값이 없거나 fixed를 모르면 None → 부르는 쪽이 지금처럼 고정 운행시간을 씀.
        """
        table = self.runtime_table
        fixed = float(fixed) if fixed is not None and pd.notna(fixed) else 0.0
        asof = runtime.usable_asof(table, date)
        if asof is None or fixed <= 0:
            return None
        key = (route, daytype, asof, fixed)
        if key not in self._run_profiles:
            values = runtime.profile(table, route, daytype, asof)
            self._run_profiles[key] = (
                None if all(v is None for v in values)
                else RunProfile(minutes=[int(round(v if v is not None else fixed)) for v in values], asof=asof,
                                measured=[v is not None for v in values]))
        return self._run_profiles[key]
