"""
버스 승객 수 예측 모델 학습 (XGBoost)

사용
  python scripts/train_bus.py               # DATA_MODE(.env) 기준 (auto: 실데이터 있으면 real)
  python scripts/train_bus.py --mode sample  # 합성 데이터로 학습 (make_sample_data.py 먼저 실행)
  python scripts/train_bus.py --profile-only # 환산 비율만 다시 만듦 (재학습 없음)
  python scripts/train_bus.py --rollback     # 지금 모델 ↔ 직전 모델 맞바꾸기 (한 번 더 실행하면 원래대로)

학습 전에 지금 모델을 models/bus/<mode>/previous/로 복사하고(직전 하나만 보존), 학습 뒤 같은 행으로 두 모델을 견줍니다
(eval/results/model_compare_<새 버전>.json). 새 모델이 더 나쁘면 --rollback을 권합니다. 되돌린 뒤에는 서버 재시작.

출력: 모델 MAE, 베이스라인(작년 같은 요일·시간) MAE, 개선율(%) → models/bus/<mode>/metrics.json
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.domains.bus.data import BusDataset  # noqa: E402
from app.domains.bus import model_versions  # noqa: E402
from app.domains.bus.forecaster import BusForecaster  # noqa: E402


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["real", "sample"], default=None)
    parser.add_argument("--profile-only", action="store_true",
                        help="모델은 그대로 두고 승차 → 구간 재차인원 환산 비율만 다시 만듦 (수 초)")
    parser.add_argument("--rollback", action="store_true",
                        help="지금 모델과 직전 모델(previous/)을 맞바꿈. 학습하지 않음")
    args = parser.parse_args()

    dataset = BusDataset(args.mode)
    forecaster = BusForecaster(dataset)
    if args.rollback:
        before, after = model_versions.swap_previous(forecaster.model_dir, forecaster.store_path)
        print(f"되돌림: 지금 모델 {before} → {after} (바꾸기 전 모델은 previous/에 있음). 서버를 다시 시작하세요.")
        return
    if not dataset.exists():
        hint = "python scripts/make_sample_data.py" if dataset.mode == "sample" else "README의 데이터 다운로드 절차"
        raise SystemExit(f"{dataset.dir} 에 데이터가 없습니다. 먼저 실행: {hint}")
    if args.profile_only:
        forecaster.rebuild_load_profile()          # 모델은 그대로라 직전 모델을 덮지 않음
        return
    archived = model_versions.archive_current(forecaster.model_dir, forecaster.store_path)
    print(f"직전 모델 보존: {archived} → {forecaster.model_dir / model_versions.PREVIOUS}" if archived
          else "보존할 기존 모델이 없습니다 (첫 학습)")
    forecaster.fit()


if __name__ == "__main__":
    main()
