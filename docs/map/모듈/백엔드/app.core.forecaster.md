---
generated: dispatch-ai-vault
kind: "모듈"
layer: "공통 계층"
source: "app/core/forecaster.py"
owners:
  - "박성훈"
features:
  - "F-02"
aliases:
  - "forecaster.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/공통"
  - "feature/F-02"
  - "owner/박성훈"
---

# app.core.forecaster

> [!info] 이 파일 한눈에
> **하는 일** — Forecaster 인터페이스, MAE·개선율 계산
> **어느 기능의 일부인가** — [[F-02 승객 수 예측]] (초기 구현(공통))
> **어디에 있나** — [[공통 계층]]: 도메인과 무관한 처리: 어댑터 인터페이스·레지스트리, RAG, LLM, 권고 공통, 챗봇
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/core/forecaster.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/core/forecaster.py) (60줄)
- 계층: [[공통 계층]]
- 기능: [[F-02 승객 수 예측]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2ecore_2eforecaster["core.forecaster"]:::me
    n_app_2edomains_2ebus_2edrift["bus.drift"]:::code --> n_app_2ecore_2eforecaster
    n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code --> n_app_2ecore_2eforecaster
    tests_n["테스트 1개가 import"]:::more -.-> n_app_2ecore_2eforecaster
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

- 이 파일을 쓰는 것: [[app.domains.bus.drift]] · [[app.domains.bus.forecaster]]

## 이 파일을 import하는 테스트

[[tests.test_forecast]]

## 주요 정의

- class [`Forecaster`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/core/forecaster.py#L12)
    - [fit](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/core/forecaster.py#L18) · [load](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/core/forecaster.py#L22) · [metrics](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/core/forecaster.py#L26)
- def [`wape_pct`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/core/forecaster.py#L30)
- def [`evaluate_mae`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/core/forecaster.py#L43)
