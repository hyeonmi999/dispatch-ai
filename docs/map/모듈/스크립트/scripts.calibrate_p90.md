---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/calibrate_p90.py"
owners:
  - "박성훈"
features:
  - "F-11"
aliases:
  - "calibrate_p90.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-11"
  - "owner/박성훈"
---

# scripts.calibrate_p90

> [!info] 이 파일 한눈에
> **하는 일** — 승객 수 상한(P90) 비율표 만들기  (F-11)
> **어느 기능의 일부인가** — [[F-11 승객 수 상한 예측]] (박성훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [scripts/calibrate_p90.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/calibrate_p90.py) (199줄)
- 계층: [[배치·도구]]
- 기능: [[F-11 승객 수 상한 예측]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2ecalibrate_5fp90["calibrate_p90"]:::me
    n_scripts_2ecalibrate_5fp90 --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_scripts_2ecalibrate_5fp90 --> n_app_2edomains_2ebus_2ecalibration["bus.calibration"]:::code
    n_scripts_2ecalibrate_5fp90 --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_scripts_2ecalibrate_5fp90 --> n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code
    classDef fe fill:#e8f0fe,stroke:#4a6fa5
    classDef api fill:#fff4e0,stroke:#c08a2e
    classDef code fill:#eaf6ea,stroke:#4a8a4a
    classDef db fill:#f3e8f8,stroke:#8a4a9a
    classDef me fill:#fffbe6,stroke:#b8860b,stroke-width:2px
    classDef more fill:#f4f4f4,stroke:#999,stroke-dasharray:3 3
    classDef guard fill:#fdecea,stroke:#c0392b
    classDef human fill:#e9f7ef,stroke:#1e8449,stroke-width:2px
    classDef opt fill:#f4f4f4,stroke:#777,stroke-dasharray:4 3
```

## 의존

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.advisor]] · [[app.domains.bus.calibration]] · [[app.domains.bus.data]] · [[app.domains.bus.forecaster]]

## 쓰는 설정값

`BUS_P90_COVERAGE_RANGE` · `BUS_P90_FIXED_RATIO` · `BUS_P90_MIN_SAMPLES` · `BUS_P90_QUANTILE` · `CONGESTION_HIGH` · `MODELS_DIR` · `PROCESSED_DIR` — [[설정값 보기]]

## 주요 정의

- def [`window`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/calibrate_p90.py#L54)
- def [`passed`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/calibrate_p90.py#L59)
- def [`fit_peak`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/calibrate_p90.py#L64)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/calibrate_p90.py#L106)
