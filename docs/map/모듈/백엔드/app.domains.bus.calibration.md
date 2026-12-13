---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/calibration.py"
owners:
  - "박성훈"
features:
  - "F-11"
aliases:
  - "calibration.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-11"
  - "owner/박성훈"
---

# app.domains.bus.calibration

> [!info] 이 파일 한눈에
> **하는 일** — 승객 수 상한(P90) 비율표 만들기·채점
> **어느 기능의 일부인가** — [[F-11 승객 수 상한 예측]] (박성훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/calibration.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/calibration.py) (183줄)
- 계층: [[도메인 계층]]
- 기능: [[F-11 승객 수 상한 예측]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2ecalibration["bus.calibration"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2ecalibration
    n_app_2edomains_2ebus_2edrift["bus.drift"]:::code --> n_app_2edomains_2ebus_2ecalibration
    n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code --> n_app_2edomains_2ebus_2ecalibration
    n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::code --> n_app_2edomains_2ebus_2ecalibration
    n_scripts_2ebacktest["backtest"]:::code --> n_app_2edomains_2ebus_2ecalibration
    n_scripts_2ecalibrate_5fp90["calibrate_p90"]:::code --> n_app_2edomains_2ebus_2ecalibration
    n_scripts_2echeck_5fdrift["check_drift"]:::code --> n_app_2edomains_2ebus_2ecalibration
    n_scripts_2ecompare_5fruntime["compare_runtime"]:::code --> n_app_2edomains_2ebus_2ecalibration
    n_scripts_2eexplain_5fprediction_5ferror["explain_prediction_error"]:::code --> n_app_2edomains_2ebus_2ecalibration
    n_scripts_2efleet_5fmargin["fleet_margin"]:::code --> n_app_2edomains_2ebus_2ecalibration
    tests_n["테스트 2개가 import"]:::more -.-> n_app_2edomains_2ebus_2ecalibration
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

- 이 파일이 쓰는 것: [[app.config]]
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[app.domains.bus.drift]] · [[app.domains.bus.forecaster]] · [[app.domains.bus.optimizer]] · [[scripts.backtest]] · [[scripts.calibrate_p90]] · [[scripts.check_drift]] · [[scripts.compare_runtime]] · [[scripts.explain_prediction_error]] · [[scripts.fleet_margin]]

## 이 파일을 import하는 테스트

[[tests.test_backtest]] · [[tests.test_calibration]]

## 쓰는 설정값

`BUS_P90_MIN_SAMPLES` · `BUS_P90_QUANTILE` · `BUS_TUNE_END` — [[설정값 보기]]

## 주요 정의

- def [`route_hour_totals`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/calibration.py#L42)
- def [`default_tune_end`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/calibration.py#L51)
- def [`split_by_date`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/calibration.py#L59)
- def [`fit_ratios`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/calibration.py#L72)
- def [`ratio_for`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/calibration.py#L95)
- def [`load_ratios`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/calibration.py#L102)
- def [`optimizer_table`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/calibration.py#L117)
- def [`upper_bound`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/calibration.py#L130)
- def [`coverage`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/calibration.py#L140)
- def [`peak_samples`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/calibration.py#L159)

## 이 파일이 나오는 곳

- AI 신뢰 장치: [[AI 신뢰 장치 보기#평균이 아니라 상한으로 증차 판단|평균이 아니라 상한으로 증차 판단]]
