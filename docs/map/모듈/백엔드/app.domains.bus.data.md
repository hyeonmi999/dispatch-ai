---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/data.py"
owners:
  - "박성훈"
features:
  - "F-01"
  - "F-02"
aliases:
  - "data.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-01"
  - "feature/F-02"
  - "owner/박성훈"
---

# app.domains.bus.data

> [!info] 이 파일 한눈에
> **하는 일** — 원천 데이터 wide→long 변환, 노선정보·좌표 로드, 원천 이상일 탐지
> **어느 기능의 일부인가** — [[F-01 승차·날씨 데이터 수집]] (초기 구현(공통)) · [[F-02 승객 수 예측]] (초기 구현(공통))
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/data.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py) (204줄)
- 계층: [[도메인 계층]]
- 기능: [[F-01 승차·날씨 데이터 수집]] · [[F-02 승객 수 예측]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2edata["bus.data"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2edata
    n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code --> n_app_2edomains_2ebus_2edata
    n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2ebacktest["backtest"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2echeck_5fdrift["check_drift"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2eexperiment_5flags["experiment_lags"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2eexperiment_5fshort_5flag["experiment_short_lag"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2eexplain_5fprediction_5ferror["explain_prediction_error"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2etrain_5fbus["train_bus"]:::code --> n_app_2edomains_2ebus_2edata
    tests_n["테스트 2개가 import"]:::more -.-> n_app_2edomains_2ebus_2edata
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
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[app.domains.bus.advisor]] · [[app.domains.bus.forecaster]] · [[scripts.backtest]] · [[scripts.check_drift]] · [[scripts.experiment_lags]] · [[scripts.experiment_short_lag]] · [[scripts.explain_prediction_error]] · [[scripts.train_bus]]

## 이 파일을 import하는 테스트

[[tests.test_backtest]] · [[tests.test_forecast]]

## 쓰는 설정값

`BUS_FLEET_OVERRIDES` · `BUS_ROUTES` · `BUS_SAMPLE_ROUTES` · `INTERIM_DIR` · `RAW_DIR` · `SAMPLE_DIR` — [[설정값 보기]]

## 주요 정의

- def [`wide_to_long`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L34)
- class [`BusDataset`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L44)
    - [exists](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L50) · [read_with_history](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L57) · [load_long](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L63) · [find_anomalies](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L97) · [section_long](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L134) · [load_section_long](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L140) · [weather](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L154) · [geo](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L160) · [route_info](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L165) · [route_info_for](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/data.py#L198)
