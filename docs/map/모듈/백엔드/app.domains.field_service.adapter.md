---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/field_service/adapter.py"
owners:
  - "박성훈"
features:
  - "F-00"
aliases:
  - "adapter.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-00"
  - "owner/박성훈"
---

# app.domains.field_service.adapter

> [!info] 이 파일 한눈에
> **하는 일** — 서비스 기사 출동 어댑터: 인터페이스·스키마만 (501)
> **어느 기능의 일부인가** — [[F-00 공통 플랫폼·도메인 확장]] (초기 구현(공통))
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/field_service/adapter.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/field_service/adapter.py) (32줄)
- 계층: [[도메인 계층]]
- 기능: [[F-00 공통 플랫폼·도메인 확장]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2efield_5fservice_2eadapter["field_service.adapter"]:::me
    n_app_2edomains["domains"]:::code --> n_app_2edomains_2efield_5fservice_2eadapter
    n_app_2edomains_2efield_5fservice_2eadapter --> n_app_2ecore_2edomain["core.domain"]:::code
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

- 이 파일이 쓰는 것: [[app.core.domain]]
- 이 파일을 쓰는 것: [[app.domains]]

## 주요 정의

- class [`FieldServicePredictRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/field_service/adapter.py#L15)
- class [`FieldServiceAdviseRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/field_service/adapter.py#L22)
- class [`FieldServiceAdapter`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/field_service/adapter.py#L26)
