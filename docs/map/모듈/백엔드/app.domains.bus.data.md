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
  - "P-7"
aliases:
  - "data.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-01"
  - "feature/F-02"
  - "feature/P-7"
  - "owner/박성훈"
---

# app.domains.bus.data

> [!info] 이 파일 한눈에
> **하는 일** — 원천 데이터 wide→long 변환, 노선정보·좌표 로드, 원천 이상일 탐지
> **어느 기능의 일부인가** — [[F-01 승차·날씨 데이터 수집]] (초기 구현(공통)) · [[F-02 승객 수 예측]] (초기 구현(공통)) · [[P-7 시간대별 운행시간]] (박성훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/data.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py) (263줄)
- 계층: [[도메인 계층]]
- 기능: [[F-01 승차·날씨 데이터 수집]] · [[F-02 승객 수 예측]] · [[P-7 시간대별 운행시간]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2edata["bus.data"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2edata
    n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code --> n_app_2edomains_2ebus_2edata
    n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2ebacktest["backtest"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2ebuild_5fruntime_5ftable["build_runtime_table"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2ebuild_5ftopis_5flinks["build_topis_links"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2ecalibrate_5fp90["calibrate_p90"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2echeck_5fdrift["check_drift"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2ecompare_5fruntime["compare_runtime"]:::code --> n_app_2edomains_2ebus_2edata
    n_scripts_2eexperiment_5flags["experiment_lags"]:::code --> n_app_2edomains_2ebus_2edata
    more_u["… 외 5개"]:::more --> n_app_2edomains_2ebus_2edata
    n_app_2edomains_2ebus_2edata --> n_app_2edomains_2ebus_2eruntime["bus.runtime"]:::code
    tests_n["테스트 3개가 import"]:::more -.-> n_app_2edomains_2ebus_2edata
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.runtime]]
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[app.domains.bus.advisor]] · [[app.domains.bus.forecaster]] · [[scripts.backtest]] · [[scripts.build_runtime_table]] · [[scripts.build_topis_links]] · [[scripts.calibrate_p90]] · [[scripts.check_drift]] · [[scripts.compare_runtime]] · [[scripts.experiment_lags]] · [[scripts.experiment_short_lag]] · [[scripts.explain_prediction_error]] · [[scripts.fleet_margin]] · [[scripts.record_topis]] · [[scripts.train_bus]]

## 이 파일을 import하는 테스트

[[tests.test_backtest]] · [[tests.test_forecast]] · [[tests.test_runtime]]

## 쓰는 설정값

`BUS_FLEET_OVERRIDES` · `BUS_ROUTES` · `BUS_RUNTIME_TABLE` · `BUS_SAMPLE_ROUTES` · `INTERIM_DIR` · `RAW_DIR` · `SAMPLE_DIR` — [[설정값 보기]]

## 주요 정의

- def [`wide_to_long`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L41)
- class [`RunProfile`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L51)
- class [`BusDataset`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L58)
    - [exists](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L65) · [read_with_history](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L72) · [load_long](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L78) · [find_anomalies](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L112) · [section_long](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L149) · [load_section_long](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L155) · [weather](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L169) · [geo](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L175) · [route_info](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L180) · [route_info_for](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L213) · [runtime_table](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L225) · [disable_runtime_table](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L238) · [run_profile](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/data.py#L243)
