---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/model_versions.py"
owners:
  - "박성훈"
features:
  - "R-3"
aliases:
  - "model_versions.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/R-3"
  - "owner/박성훈"
---

# app.domains.bus.model_versions

> [!info] 이 파일 한눈에
> **하는 일** — 직전 모델 보존 · 새 모델과 같은 행으로 오차 비교 · 되돌리기 권고 (점검표 #22)
> **어느 기능의 일부인가** — [[R-3 모델 점검·재학습 권고]] (박성훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/model_versions.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/model_versions.py) (147줄)
- 계층: [[도메인 계층]]
- 기능: [[R-3 모델 점검·재학습 권고]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2emodel_5fversions["bus.model_versions"]:::me
    n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code --> n_app_2edomains_2ebus_2emodel_5fversions
    n_scripts_2etrain_5fbus["train_bus"]:::code --> n_app_2edomains_2ebus_2emodel_5fversions
    tests_n["테스트 1개가 import"]:::more -.-> n_app_2edomains_2ebus_2emodel_5fversions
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

- 이 파일을 쓰는 것: [[app.domains.bus.forecaster]] · [[scripts.train_bus]]

## 이 파일을 import하는 테스트

[[tests.test_model_versions]]

## 주요 정의

- def [`has_model`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/model_versions.py#L38)
- def [`archive_current`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/model_versions.py#L42)
- def [`previous_version`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/model_versions.py#L61)
- def [`swap_previous`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/model_versions.py#L66)
- def [`error_summary`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/model_versions.py#L97)
- def [`compare_rows`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/model_versions.py#L108)
- def [`verdict`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/model_versions.py#L134)
- 그 밖에 내부 함수(`_`로 시작) 1개
