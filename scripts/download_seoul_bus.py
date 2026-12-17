"""
서울 열린데이터광장 버스 승객/운행 데이터 다운로드 + 노선 필터링

- OA-21219 노선별 정류장별 승차 승객수 (1일 1시간 단위)
- OA-21220 노선별 정류장별 버스 운행횟수 (1일 1시간 단위)
- OA-21218 노선별 정류장 구간별 승객수(재차인원) (1일 1시간 단위)
- OA-21217 노선별 정류장 구간별 평균 운행시간 (1일 1시간 단위, 초) → scripts/build_runtime_table.py
  기본 실행(--datasets 생략)에는 들어가지 않습니다. 따로 받을 때만 --datasets OA-21217

zip 하나씩 받아서 대상 노선만 걸러 parquet 조각으로 저장하고, 원본 zip은 바로 삭제합니다.
조각이 이미 있으면 건너뛰므로 중간에 끊겨도 다시 실행하면 이어서 받습니다.

사용 예)
    python scripts/download_seoul_bus.py
    python scripts/download_seoul_bus.py --routes 143 272 --datasets OA-21219
    # 과거 1년 추가 (작년 같은 주 비교용) → boarding_history.parquet 등으로 따로 저장
    python scripts/download_seoul_bus.py --datasets OA-21219 OA-21220 \
        --seqs 2408 2409 2410 2411 2412 2501 2502 2503 2504 2505 2506 2507 2508 2509 \
        --min-date 20240826 --max-date 20250928 --suffix _history
    # 새로 공개된 주만 기존 parquet에 추가 (주간 파일은 매주 월요일 공개)
    python scripts/download_seoul_bus.py --seqs 261109 --append
    # 구간 운행시간 (시간대별 한 바퀴 운행시간 표용, 이슈 #42)
    python scripts/download_seoul_bus.py --datasets OA-21217
"""

import argparse
import io
import time
import zipfile
from pathlib import Path

import pandas as pd
import requests

# =========================================================
# 1. 설정
# =========================================================

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PARTS_DIR = ROOT / "data" / "interim" / "parts"
OUT_DIR = ROOT / "data" / "interim"

DOWNLOAD_URL = "https://datafile.seoul.go.kr/bigfile/iot/inf/nio_download.do?&useCache=false"
REFERER = "https://data.seoul.go.kr/dataList/{inf_id}/S/1/datasetView.do"
ROUTE_ID_FILE = RAW_DIR / "서울시버스노선ID정보(20260902).xlsx"

DEFAULT_ROUTES = ["143", "272", "160", "150", "271"]

# 월간 seq = YYMM (월간 zip 안에는 그 달에 공개된 주간 CSV 여러 개가 들어 있음)
# 주간 seq = 공개일 YYMMDD (최근 8주만 주간 파일로 제공)
# 2026-12-09 목록 기준: 9·10월 주간 파일(260907~261026)은 월간 2609·2610으로 합쳐져 예전 seq는 "잘못된 접근"을 돌려줌.
# 261207 = 11/23~11/29 주, 261214 = 11/30~12/06 주 (공개일 월요일, 8일 전 일요일까지)
MONTHLY_SEQS = ["2509", "2510", "2511", "2512", "2601", "2602", "2603",
                "2604", "2605", "2606", "2607", "2608", "2609", "2610"]
WEEKLY_SEQS = ["261102", "261109", "261116", "261123", "261130", "261207", "261214"]
# 구간 재차인원은 검증 구간 시작(9/1) 전 주부터: 8월 말 주가 든 월간 2609부터
SECTION_SEQS = ["2609", "2610"] + WEEKLY_SEQS
# OA-21217은 공개 일정이 달라 seq가 다름 (2026-11-28 목록 기준, 261123 = 11/09~11/15 주).
# 2026-12-09: 10월 주간 파일(261005~261026)이 월간 묶음 2610으로 합쳐져 예전 seq는 "잘못된 접근"을 돌려줌
RUNTIME_SEQS = ["2605", "2606", "2607", "2608", "2609", "2610",
                "261102", "261109", "261116", "261123", "261130", "261207", "261214"]

DATASETS = {
    "OA-21219": {"name": "boarding", "seqs": MONTHLY_SEQS + WEEKLY_SEQS,
                 "key": ["기준_날짜", "노선_ID", "정류장_ID"]},
    "OA-21220": {"name": "dispatch", "seqs": MONTHLY_SEQS + WEEKLY_SEQS,
                 "key": ["기준_날짜", "노선_ID", "정류장_ID"]},
    "OA-21218": {"name": "section", "seqs": SECTION_SEQS,
                 "key": ["기준_날짜", "노선_ID", "출발_정류장_ID", "도착_정류장_ID"]},
    # 구간 운행시간: 학습·튜닝 구간(2026-09~)의 3주 앞 계획에 쓰려면 그 8주 전(6월)부터 필요
    "OA-21217": {"name": "runtime", "seqs": RUNTIME_SEQS,
                 "key": ["기준_날짜", "노선_ID", "출발_정류장_ID", "도착_정류장_ID"]},
}
DEFAULT_DATASETS = ["OA-21219", "OA-21220", "OA-21218"]   # 기본 실행에서 받는 것 (OA-21217은 따로)

ID_COLS = {"기준_날짜", "노선_ID", "정류장_ID", "출발_정류장_ID", "도착_정류장_ID"}
MIN_DATE = "20250929"  # 2025-10을 포함하는 첫 주(월요일)


# =========================================================
# 2. 노선번호 → ROUTE_ID
# =========================================================

def resolve_route_ids(route_names):
    ids = pd.read_excel(ROUTE_ID_FILE, dtype=str)
    mapping = dict(zip(ids["노선명"], ids["ROUTEID"]))
    missing = [r for r in route_names if r not in mapping]
    if missing:
        raise SystemExit(f"노선ID정보에 없는 노선: {missing}")
    return {mapping[r]: r for r in route_names}


# =========================================================
# 3. 다운로드 + 필터링
# =========================================================

def download_zip(inf_id, seq, retries=3):
    data = {"infId": inf_id, "seqNo": "", "seq": seq, "infSeq": "3"}
    headers = {"Referer": REFERER.format(inf_id=inf_id)}
    for attempt in range(1, retries + 1):
        try:
            res = requests.post(DOWNLOAD_URL, data=data, headers=headers, timeout=300)
            res.raise_for_status()
            if not res.content.startswith(b"PK"):
                raise ValueError(f"zip 아님 ({len(res.content)} bytes)")
            return res.content
        except Exception as e:
            print(f"  ⚠️ {inf_id} seq={seq} 시도 {attempt} 실패: {e}")
            time.sleep(5 * attempt)
    raise RuntimeError(f"{inf_id} seq={seq} 다운로드 실패")


def filter_csv(raw_bytes, route_ids):
    """CSV를 청크로 읽어 대상 노선만 남깁니다. (원본은 cp949)"""
    frames = []
    reader = pd.read_csv(io.BytesIO(raw_bytes), encoding="cp949", dtype=str, chunksize=200_000)
    for chunk in reader:
        frames.append(chunk[chunk["노선_ID"].isin(route_ids)])
    return pd.concat(frames, ignore_index=True)


def process(inf_id, seq, route_ids):
    cfg = DATASETS[inf_id]
    part = PARTS_DIR / f"{cfg['name']}_{seq}.parquet"
    if part.exists():
        print(f"  ⏭️ {part.name} 이미 있음")
        return

    t0 = time.time()
    content = download_zip(inf_id, seq)
    size_mb = len(content) / 1e6

    frames = []
    with zipfile.ZipFile(io.BytesIO(content)) as zf:
        for member in zf.namelist():
            if member.endswith(".csv"):
                frames.append(filter_csv(zf.read(member), route_ids))
    del content  # 원본 zip은 디스크에 남기지 않음

    df = pd.concat(frames, ignore_index=True)
    PARTS_DIR.mkdir(parents=True, exist_ok=True)
    df.to_parquet(part, index=False)
    print(f"  ✅ {part.name}: zip {size_mb:.0f}MB → {len(df):,}행 ({time.time() - t0:.0f}s)")


# =========================================================
# 4. 조각 병합 (중복 날짜 제거, 시간대 컬럼 숫자 변환)
# =========================================================

def merge_parts(inf_id, route_ids, seqs, min_date=MIN_DATE, max_date="99999999", suffix="", append=False):
    cfg = DATASETS[inf_id]
    out = OUT_DIR / f"{cfg['name']}{suffix}.parquet"
    parts = [PARTS_DIR / f"{cfg['name']}_{seq}.parquet" for seq in seqs]
    frames = [pd.read_parquet(p) for p in parts if p.exists()]
    if append and out.exists():
        frames.insert(0, pd.read_parquet(out).drop(columns="노선명"))
    df = pd.concat(frames, ignore_index=True)

    df = df[df["노선_ID"].isin(route_ids) & df["기준_날짜"].between(min_date, max_date)]
    df = df.drop_duplicates(subset=cfg["key"], keep="last")

    num_cols = [c for c in df.columns if c not in ID_COLS]
    df[num_cols] = df[num_cols].apply(pd.to_numeric, errors="coerce")
    df.insert(1, "노선명", df["노선_ID"].map(route_ids))
    df = df.sort_values(cfg["key"]).reset_index(drop=True)

    df.to_parquet(out, index=False)
    print(f"📦 {out.relative_to(ROOT)}: {len(df):,}행, "
          f"{df['기준_날짜'].min()} ~ {df['기준_날짜'].max()}, 날짜 {df['기준_날짜'].nunique()}일")


# =========================================================
# 5. 실행
# =========================================================

def main():
    parser = argparse.ArgumentParser(description="서울 버스 승객/운행 데이터 다운로드")
    parser.add_argument("--routes", nargs="+", default=DEFAULT_ROUTES, help="노선번호 (예: 143 272)")
    parser.add_argument("--datasets", nargs="+", default=DEFAULT_DATASETS, choices=list(DATASETS))
    parser.add_argument("--seqs", nargs="+", default=None, help="받을 파일 seq (월간 YYMM / 주간 YYMMDD). 기본: 데이터셋별 설정")
    parser.add_argument("--min-date", default=MIN_DATE)
    parser.add_argument("--max-date", default="99999999")
    parser.add_argument("--suffix", default="", help="출력 파일명 접미사 (예: _history)")
    parser.add_argument("--append", action="store_true", help="기존 parquet에 새 조각을 합침 (같은 키는 새 값 우선)")
    args = parser.parse_args()

    route_ids = resolve_route_ids(args.routes)
    print(f"대상 노선: {route_ids}")

    for inf_id in args.datasets:
        print(f"\n===== {inf_id} ({DATASETS[inf_id]['name']}) =====")
        seqs = args.seqs or DATASETS[inf_id]["seqs"]
        for seq in seqs:
            process(inf_id, seq, route_ids)
        merge_parts(inf_id, route_ids, seqs, args.min_date, args.max_date, args.suffix, args.append)


if __name__ == "__main__":
    main()
