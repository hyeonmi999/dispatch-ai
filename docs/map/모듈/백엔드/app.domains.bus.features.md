---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/features.py"
owners:
  - "박성훈"
features:
  - "F-02"
aliases:
  - "features.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-02"
  - "owner/박성훈"
---

# app.domains.bus.features

> [!info] 이 파일 한눈에
> **하는 일** — 달력·공휴일·방학·날씨·lag(21일 이상 과거) 피처
> **어느 기능의 일부인가** — [[F-02 승객 수 예측]] (초기 구현(공통))
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/features.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/features.py) (117줄)
- 계층: [[도메인 계층]]
- 기능: [[F-02 승객 수 예측]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2efeatures["bus.features"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2efeatures
    n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code --> n_app_2edomains_2ebus_2efeatures
    n_app_2edomains_2ebus_2eruntime["bus.runtime"]:::code --> n_app_2edomains_2ebus_2efeatures
    n_app_2edomains_2ebus_2etraffic["bus.traffic"]:::code --> n_app_2edomains_2ebus_2efeatures
    n_scripts_2ebuild_5ftopis_5fspeed["build_topis_speed"]:::code --> n_app_2edomains_2ebus_2efeatures
    n_scripts_2eexperiment_5flags["experiment_lags"]:::code --> n_app_2edomains_2ebus_2efeatures
    n_scripts_2eexperiment_5fshort_5flag["experiment_short_lag"]:::code --> n_app_2edomains_2ebus_2efeatures
    n_scripts_2emake_5fsample_5fdata["make_sample_data"]:::code --> n_app_2edomains_2ebus_2efeatures
    tests_n["테스트 3개가 import"]:::more -.-> n_app_2edomains_2ebus_2efeatures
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
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[app.domains.bus.forecaster]] · [[app.domains.bus.runtime]] · [[app.domains.bus.traffic]] · [[scripts.build_topis_speed]] · [[scripts.experiment_lags]] · [[scripts.experiment_short_lag]] · [[scripts.make_sample_data]]

## 이 파일을 import하는 테스트

[[tests.test_forecast]] · [[tests.test_review_history]] · [[tests.test_route_info_runtime]]

## 쓰는 설정값

`SCHOOL_VACATIONS` — [[설정값 보기]]

## 주요 정의

- def [`kr_holidays`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/features.py#L38)
- def [`daytype_of`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/features.py#L42)
- def [`add_calendar`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/features.py#L50)
- def [`add_weather`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/features.py#L67)
- def [`add_lags`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/features.py#L89)
- def [`encode_categories`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/features.py#L100)
- def [`build_features`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/features.py#L106)

## 이 파일이 나오는 곳

- AI 신뢰 장치: [[AI 신뢰 장치 보기#미래를 보지 않는 학습|미래를 보지 않는 학습]]
