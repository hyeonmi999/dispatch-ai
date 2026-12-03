"""직전 모델 보존·비교·되돌리기 (app/domains/bus/model_versions.py, 제출 점검표 #22)"""
import json

import pandas as pd
import pytest

from app.domains.bus import model_versions as mv


def _write_model(model_dir, store, version, p90=True):
    model_dir.mkdir(parents=True, exist_ok=True)
    (model_dir / "model.json").write_text(f"model {version}")
    (model_dir / "meta.json").write_text(json.dumps({"model_version": version}))
    (model_dir / "metrics.json").write_text("{}")
    (model_dir / "load_profile.parquet").write_text(f"profile {version}")
    if p90:
        (model_dir / "p90.json").write_text(f"p90 {version}")
    store.write_text(f"store {version}")


def test_archive_keeps_only_the_latest_previous(tmp_path):
    model_dir, store = tmp_path / "real", tmp_path / "store.parquet"
    assert mv.archive_current(model_dir, store) is None          # 첫 학습: 보존할 것 없음
    _write_model(model_dir, store, "v1")
    assert mv.archive_current(model_dir, store) == "v1"
    _write_model(model_dir, store, "v2")
    assert mv.archive_current(model_dir, store) == "v2"           # 직전 하나만 (v1은 지움)
    prev = model_dir / mv.PREVIOUS
    assert (prev / "model.json").read_text() == "model v2" and (prev / mv.STORE_FILE).read_text() == "store v2"
    assert not (model_dir / f"{mv.PREVIOUS}.tmp").exists()
    assert (model_dir / "model.json").read_text() == "model v2"   # 복사라 지금 모델은 그대로


def test_rollback_swaps_and_twice_restores(tmp_path):
    model_dir, store = tmp_path / "real", tmp_path / "store.parquet"
    _write_model(model_dir, store, "old")
    mv.archive_current(model_dir, store)
    _write_model(model_dir, store, "new", p90=False)               # 재학습 직후: p90.json은 아직 안 만듦
    (model_dir / "p90.json").unlink(missing_ok=True)

    assert mv.swap_previous(model_dir, store) == ("new", "old")
    assert (model_dir / "model.json").read_text() == "model old" and store.read_text() == "store old"
    assert (model_dir / "p90.json").read_text() == "p90 old"
    assert mv.previous_version(model_dir) == "new"
    assert not (model_dir / mv.PREVIOUS / "p90.json").exists()

    assert mv.swap_previous(model_dir, store) == ("old", "new")    # 한 번 더 → 원래대로
    assert (model_dir / "model.json").read_text() == "model new" and store.read_text() == "store new"
    assert not (model_dir / "p90.json").exists()


def test_rollback_without_previous_fails(tmp_path):
    model_dir, store = tmp_path / "real", tmp_path / "store.parquet"
    _write_model(model_dir, store, "only")
    with pytest.raises(FileNotFoundError):
        mv.swap_previous(model_dir, store)


def test_error_summary_mae_and_wape():
    s = mv.error_summary([10, 0, 30], [12, 1, 27])
    assert s == {"n": 3, "mae": 2.0, "wape_pct": 15.0}             # (2+1+3) / 40
    assert mv.error_summary([], []) == {"n": 0, "mae": None, "wape_pct": None}
    assert mv.error_summary([0, 0], [1, 1])["wape_pct"] is None    # 실제 합 0


def _rows():
    d = pd.Timestamp
    return pd.DataFrame({
        "date": [d("2026-11-01")] * 2 + [d("2026-11-10")] * 2,
        "route": ["1", "1", "1", "1"], "stop_id": ["a", "b", "a", "b"], "hour": [8, 8, 8, 8],
        "boarding": [10.0, 10.0, 10.0, 10.0],
        "pred_new": [10.0, 10.0, 14.0, 14.0],
        "pred_prev": [12.0, 12.0, 11.0, 11.0],
    })


def test_compare_splits_earlier_and_new_dates_and_judges_on_new():
    blocks = mv.compare_rows(_rows(), pd.Timestamp("2026-11-05"))
    assert blocks["earlier_dates"]["stop_hour"]["new"]["mae"] == 0.0
    assert blocks["earlier_dates"]["stop_hour"]["previous"]["mae"] == 2.0
    assert blocks["new_dates"]["route_hour"]["new"] == {"n": 1, "mae": 8.0, "wape_pct": 40.0}
    v = mv.verdict(blocks)
    assert v["basis"] == "new_dates" and v["worse"] is True and "--rollback" in v["message"]


def test_verdict_falls_back_to_earlier_dates_and_tolerates_tiny_noise():
    rows = _rows().iloc[:2].assign(pred_new=[12.01, 12.01])        # MAE 2.01 vs 직전 2.0 → 1% 안의 차이
    v = mv.verdict(mv.compare_rows(rows, pd.Timestamp("2026-11-05")))
    assert v["basis"] == "earlier_dates" and v["worse"] is False
    assert mv.verdict({})["basis"] is None
