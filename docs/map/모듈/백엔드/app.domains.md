---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/__init__.py"
owners:
  - "박성훈"
features:
  - "F-00"
aliases:
  - "__init__.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-00"
  - "owner/박성훈"
---

# app.domains

> [!info] 이 파일 한눈에
> **하는 일** — register_all(): 버스·물류·출동 어댑터 등록
> **어느 기능의 일부인가** — [[F-00 공통 플랫폼·도메인 확장]] (초기 구현(공통))
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/__init__.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/__init__.py) (17줄)
- 계층: [[도메인 계층]]
- 기능: [[F-00 공통 플랫폼·도메인 확장]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains["domains"]:::me
    n_app_2emain["main"]:::api --> n_app_2edomains
    n_app_2edomains --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_app_2edomains --> n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code
    n_app_2edomains --> n_app_2edomains_2efield_5fservice_2eadapter["field_service.adapter"]:::code
    n_app_2edomains --> n_app_2edomains_2elogistics_2eadapter["logistics.adapter"]:::code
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

- 이 파일이 쓰는 것: [[app.core.registry]] · [[app.domains.bus.adapter]] · [[app.domains.field_service.adapter]] · [[app.domains.logistics.adapter]]
- 이 파일을 쓰는 것: [[app.main]]

## 주요 정의

- def [`register_all`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/__init__.py#L9)
