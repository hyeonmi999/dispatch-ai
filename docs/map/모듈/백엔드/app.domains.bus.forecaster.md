---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/forecaster.py"
owners:
  - "박성훈"
  - "오정훈"
features:
  - "F-02"
aliases:
  - "forecaster.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-02"
  - "owner/박성훈"
  - "owner/오정훈"
---

# app.domains.bus.forecaster

> [!info] 이 파일 한눈에
> **하는 일** — XGBoost 학습·시간순 분할(누수 assert)·배치 추론, 저장된 예측 조회
> **어느 기능의 일부인가** — [[F-02 승객 수 예측]] (초기 구현(공통))
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]], [[오정훈]]

- 원문: [app/domains/bus/forecaster.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py) (408줄)
- 계층: [[도메인 계층]]
- 기능: [[F-02 승객 수 예측]]
- 고친 사람 (커밋 많은 순): [[박성훈]], [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2eforecaster
    n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code --> n_app_2edomains_2ebus_2eforecaster
    n_scripts_2ebacktest["backtest"]:::code --> n_app_2edomains_2ebus_2eforecaster
    n_scripts_2echeck_5fdrift["check_drift"]:::code --> n_app_2edomains_2ebus_2eforecaster
    n_scripts_2eexplain_5fprediction_5ferror["explain_prediction_error"]:::code --> n_app_2edomains_2ebus_2eforecaster
    n_scripts_2etrain_5fbus["train_bus"]:::code --> n_app_2edomains_2ebus_2eforecaster
    n_app_2edomains_2ebus_2eforecaster --> n_app_2ecore_2eforecaster["core.forecaster"]:::code
    n_app_2edomains_2ebus_2eforecaster --> n_app_2edomains_2ebus_2ecalibration["bus.calibration"]:::code
    n_app_2edomains_2ebus_2eforecaster --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_app_2edomains_2ebus_2eforecaster --> n_app_2edomains_2ebus_2efeatures["bus.features"]:::code
    tests_n["테스트 2개가 import"]:::more -.-> n_app_2edomains_2ebus_2eforecaster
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.forecaster]] · [[app.domains.bus.calibration]] · [[app.domains.bus.data]] · [[app.domains.bus.features]]
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[app.domains.bus.advisor]] · [[scripts.backtest]] · [[scripts.check_drift]] · [[scripts.explain_prediction_error]] · [[scripts.train_bus]]

## 이 파일을 import하는 테스트

[[tests.test_backtest]] · [[tests.test_forecast]]

## 쓰는 설정값

`BUS_EARLY_STOP_DAYS` · `BUS_LOAD_WINDOW_HOURS` · `BUS_VALID_START` · `BUS_XGB_EARLY_STOP_ROUNDS` · `BUS_XGB_MAX_TREES` · `MODELS_DIR` · `PROCESSED_DIR` — [[설정값 보기]]

## 주요 정의

- def [`trips_source_date`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L60)
- def [`forward_window`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L76)
- class [`BusForecaster`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L88)
    - [model_version](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L99) · [split_dates](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L106) · [fit](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L114) · [_evaluate](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L223) · [_print_metrics](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L257) · [_save_load_profile](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L280) · [rebuild_load_profile](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L289) · [_build_load_profile](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L297) · [load](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L323) · [ready](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L333) · [metrics](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L336) · [date_range](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L343) · [excluded_by_date](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L357) · [day_frame](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L365) · [_future_frames](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L377) · [profile_for](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/forecaster.py#L401)

## 이 파일이 나오는 곳

- AI 신뢰 장치: [[AI 신뢰 장치 보기#미래를 보지 않는 학습|미래를 보지 않는 학습]]
