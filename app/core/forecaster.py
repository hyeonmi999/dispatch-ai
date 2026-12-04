# ==================================================
# 수요 예측 공통 인터페이스 (Forecaster)
# ==================================================
# 도메인마다 예측 대상은 다르지만(버스 승객 수, 물류 화물량, 출동 건수)
# "학습 → 평가(모델 vs 베이스라인) → 예측" 흐름은 같습니다.

from abc import ABC, abstractmethod

import numpy as np


class Forecaster(ABC):
    """도메인 공통 수요 예측기"""

    model_version: str = ""

    @abstractmethod
    def fit(self) -> dict:
        """학습 후 평가 지표(dict)를 반환"""

    @abstractmethod
    def load(self) -> bool:
        """저장된 모델 로드. 성공 여부 반환"""

    @abstractmethod
    def metrics(self) -> dict:
        """마지막 학습의 평가 지표"""


def wape_pct(y_true, y_pred) -> float | None:
    """WAPE(%) = Σ|실제 − 예측| ÷ Σ실제 × 100. 실제 합이 0이거나 행이 없으면 None

    MAE는 승객이 많은 날·시간의 오차가 그대로 크게 잡히고, WAPE는 그 기간 전체 승객 대비 오차라
    추석처럼 승객 수 자체가 크게 달라지는 기간끼리 견주기 쉽습니다 (점검표 #23).
    """
    y_true = np.asarray(y_true, dtype=float)
    total = float(np.sum(y_true))
    if not len(y_true) or total <= 0:
        return None
    return round(float(np.sum(np.abs(y_true - np.asarray(y_pred, dtype=float)))) / total * 100, 2)


def evaluate_mae(y_true, y_model, y_baseline) -> dict:
    """모델과 베이스라인의 MAE·WAPE 및 개선율(%) (모두 같은 행)

    개선율 = (베이스라인 MAE - 모델 MAE) / 베이스라인 MAE × 100
    """
    y_true = np.asarray(y_true, dtype=float)
    mae_model = float(np.mean(np.abs(y_true - np.asarray(y_model, dtype=float))))
    mae_base = float(np.mean(np.abs(y_true - np.asarray(y_baseline, dtype=float))))
    improvement = (mae_base - mae_model) / mae_base * 100 if mae_base > 0 else 0.0
    return {
        "n": int(len(y_true)),
        "model_mae": round(mae_model, 4),
        "baseline_mae": round(mae_base, 4),
        "improvement_pct": round(improvement, 2),
        "model_wape_pct": wape_pct(y_true, y_model),
        "baseline_wape_pct": wape_pct(y_true, y_baseline),
    }
