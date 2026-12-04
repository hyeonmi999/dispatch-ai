# ==================================================
# 직전 모델 보존 · 새 모델과 비교 · 되돌리기  (제출 점검표 #22, 수업 AIOps "현재 + 직전 모델")
# ==================================================
# 재학습(scripts/train_bus.py)은 models/bus/<mode>/의 모델 파일과 data/processed/bus_<mode>_store.parquet(예측 저장소)를
# 덮어씁니다. 그래서 학습 전에 지금 모델을 models/bus/<mode>/previous/로 복사해 두고(직전 것 하나만),
# 학습이 끝나면 두 모델에 **같은 입력 행**을 넣어 오차를 견줍니다. 새 모델이 더 나쁘면 되돌리기를 권합니다.
#
# 비교 행: 두 모델 모두 학습·조기 종료에 쓰지 않은 날짜(각자의 검증 시작일 중 늦은 날 이후)의 실측 행.
#   - 기존 평가 구간: 직전 모델이 마지막으로 본 실측 날짜까지
#   - 새로 들어온 날짜: 그 뒤 (재학습의 이유가 된 새 주. 있으면 판정은 이 구간으로)
# 두 모델 모두 같은 피처(같은 날씨·운행횟수·3~6주 전 승객)로 예측하므로 입력 차이 없이 모델만 비교됩니다.
# (직전 모델이 3주 전에 미리 낸 예측은 날씨·운행횟수를 어림값으로 써서, 새 모델의 다시 돌린 예측과 바로 견주면 불공정)
#
# 되돌리기는 지금 ↔ 직전을 맞바꿉니다. 한 번 더 실행하면 원래대로 돌아옵니다. 서버를 다시 시작해야 반영됩니다.

import json
import shutil
from pathlib import Path

import numpy as np
import pandas as pd

PREVIOUS = "previous"
MODEL_FILES = ("model.json", "meta.json", "metrics.json", "load_profile.parquet", "p90.json")
STORE_FILE = "store.parquet"
KEYS = ["date", "route", "stop_id", "hour"]
# 새 모델 MAE가 직전보다 이 비율 넘게 크면 "나빠짐" (같은 데이터로 다시 학습해도 생기는 작은 흔들림은 무시)
WORSE_TOLERANCE = 0.01


def _version(meta_path: Path) -> str | None:
    try:
        return json.loads(meta_path.read_text(encoding="utf-8")).get("model_version")
    except (OSError, json.JSONDecodeError):
        return None


def has_model(model_dir: Path, store_path: Path) -> bool:
    return (model_dir / "model.json").exists() and (model_dir / "meta.json").exists() and store_path.exists()


def archive_current(model_dir: Path, store_path: Path) -> str | None:
    """지금 모델을 model_dir/previous/로 복사 (그 전 직전 모델은 지움). 모델이 없으면 None, 있으면 그 버전 이름

    복사가 끝난 뒤에 바꿔 넣으므로, 복사 도중 멈춰도 원래 previous/는 남습니다.
    """
    if not has_model(model_dir, store_path):
        return None
    prev, tmp = model_dir / PREVIOUS, model_dir / f"{PREVIOUS}.tmp"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    for name in MODEL_FILES:
        if (model_dir / name).exists():
            shutil.copy2(model_dir / name, tmp / name)
    shutil.copy2(store_path, tmp / STORE_FILE)
    shutil.rmtree(prev, ignore_errors=True)
    tmp.rename(prev)
    return _version(prev / "meta.json")


def previous_version(model_dir: Path) -> str | None:
    prev = model_dir / PREVIOUS
    return _version(prev / "meta.json") if (prev / "model.json").exists() and (prev / STORE_FILE).exists() else None


def swap_previous(model_dir: Path, store_path: Path) -> tuple[str | None, str | None]:
    """되돌리기: 지금 모델 ↔ 직전 모델을 맞바꿈. 반환 (바꾸기 전 지금 버전, 바꾼 뒤 지금 버전)

    직전 모델에 없는 파일(예: 재학습 뒤 만든 p90.json)은 지금 쪽에서도 빠집니다 → 그 모델로 다시 만들어야 함.
    """
    prev = model_dir / PREVIOUS
    if previous_version(model_dir) is None:
        raise FileNotFoundError(f"되돌릴 직전 모델이 없습니다: {prev}")
    if not has_model(model_dir, store_path):
        raise FileNotFoundError(f"지금 모델이 없습니다: {model_dir}")
    before = _version(model_dir / "meta.json")
    hold = model_dir / f"{PREVIOUS}.swap"
    shutil.rmtree(hold, ignore_errors=True)
    hold.mkdir()
    for name in MODEL_FILES:                       # 지금 → hold
        if (model_dir / name).exists():
            shutil.move(str(model_dir / name), hold / name)
    shutil.move(str(store_path), hold / STORE_FILE)
    for name in MODEL_FILES:                       # 직전 → 지금
        if (prev / name).exists():
            shutil.move(str(prev / name), model_dir / name)
    shutil.move(str(prev / STORE_FILE), store_path)
    shutil.rmtree(prev)
    hold.rename(prev)                              # hold → 직전
    return before, _version(model_dir / "meta.json")


# ==================================================
# 비교
# ==================================================

def error_summary(actual, pred) -> dict:
    """MAE와 WAPE(오차 합 ÷ 실제 합, %). 행이 없으면 None 값"""
    actual, pred = np.asarray(actual, dtype=float), np.asarray(pred, dtype=float)
    if not len(actual):
        return {"n": 0, "mae": None, "wape_pct": None}
    err = np.abs(actual - pred)
    total = actual.sum()
    return {"n": int(len(actual)), "mae": round(float(err.mean()), 4),
            "wape_pct": round(float(err.sum() / total * 100), 2) if total > 0 else None}


def compare_rows(rows: pd.DataFrame, prev_last_observed: pd.Timestamp | None) -> dict:
    """rows: KEYS + boarding·pred_new·pred_prev (두 모델 모두 학습에 안 쓴 실측 행)

    정류장·시간 단위와 노선·시간 합계 단위로 두 모델의 MAE·WAPE를 냅니다.
    """
    def block(g: pd.DataFrame) -> dict:
        agg = g.groupby(["date", "route", "hour"], observed=True)[["boarding", "pred_new", "pred_prev"]].sum()
        out = {"dates": [f"{g['date'].min():%Y-%m-%d}", f"{g['date'].max():%Y-%m-%d}"] if len(g) else None}
        for unit, frame in (("stop_hour", g), ("route_hour", agg)):
            out[unit] = {"new": error_summary(frame["boarding"], frame["pred_new"]),
                         "previous": error_summary(frame["boarding"], frame["pred_prev"])}
        return out

    blocks = {}
    if prev_last_observed is not None:
        old = rows[rows["date"] <= prev_last_observed]
        new = rows[rows["date"] > prev_last_observed]
        if len(old):
            blocks["earlier_dates"] = block(old)
        if len(new):
            blocks["new_dates"] = block(new)
    elif len(rows):
        blocks["earlier_dates"] = block(rows)
    return blocks


def verdict(blocks: dict) -> dict:
    """새로 들어온 날짜가 있으면 그 구간, 없으면 기존 평가 구간의 정류장·시간 MAE로 판정"""
    basis = "new_dates" if "new_dates" in blocks else "earlier_dates" if "earlier_dates" in blocks else None
    if basis is None:
        return {"basis": None, "worse": None, "message": "두 모델 모두 학습에 쓰지 않은 실측 행이 없어 비교하지 못했습니다"}
    m = blocks[basis]["stop_hour"]
    new_mae, prev_mae = m["new"]["mae"], m["previous"]["mae"]
    worse = bool(new_mae > prev_mae * (1 + WORSE_TOLERANCE))
    where = "새로 들어온 날짜" if basis == "new_dates" else "기존 평가 구간"
    message = (f"{where}에서 새 모델 MAE {new_mae:.3f}명 vs 직전 {prev_mae:.3f}명 → "
               + ("새 모델이 나빠졌습니다. 되돌리기를 검토하세요: python scripts/train_bus.py --rollback" if worse
                  else "새 모델을 유지합니다"))
    return {"basis": basis, "worse": worse, "tolerance_pct": WORSE_TOLERANCE * 100, "message": message}
