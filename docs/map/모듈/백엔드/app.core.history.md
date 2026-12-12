---
generated: dispatch-ai-vault
kind: "모듈"
layer: "공통 계층"
source: "app/core/history.py"
owners:
  - "박성훈"
features:
  - "F-07"
aliases:
  - "history.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/공통"
  - "feature/F-07"
  - "owner/박성훈"
---

# app.core.history

> [!info] 이 파일 한눈에
> **하는 일** — 지난 검토 이력 → 다음 권고: 권고 API가 DB의 지난 검토를 읽어 붙임. 실패하면 이력 없이 권고 (점검표 #9)
> **어느 기능의 일부인가** — [[F-07 권고 검토·이력]] (초기 구현(공통))
> **어디에 있나** — [[공통 계층]]: 도메인과 무관한 처리: 어댑터 인터페이스·레지스트리, RAG, LLM, 권고 공통, 챗봇
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/core/history.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/core/history.py) (28줄)
- 계층: [[공통 계층]]
- 기능: [[F-07 권고 검토·이력]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2ecore_2ehistory["core.history"]:::me
    n_app_2eapi_2eroutes["api.routes"]:::api --> n_app_2ecore_2ehistory
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2ecore_2ehistory
    n_app_2ecore_2ehistory --> n_app_2edb_2erepository["db.repository"]:::db
    tests_n["테스트 1개가 import"]:::more -.-> n_app_2ecore_2ehistory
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

- 이 파일이 쓰는 것: [[app.db.repository]]
- 이 파일을 쓰는 것: [[app.api.routes]] · [[app.domains.bus.adapter]]

## 이 파일을 import하는 테스트

[[tests.test_review_history]]

## 주요 정의

- def [`past_reviews_for`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/core/history.py#L16)
