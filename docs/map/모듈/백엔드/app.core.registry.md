---
generated: dispatch-ai-vault
kind: "모듈"
layer: "공통 계층"
source: "app/core/registry.py"
owners:
  - "박성훈"
features:
  - "F-00"
aliases:
  - "registry.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/공통"
  - "feature/F-00"
  - "owner/박성훈"
---

# app.core.registry

> [!info] 이 파일 한눈에
> **하는 일** — 도메인 레지스트리: 이름으로 어댑터를 찾음
> **어느 기능의 일부인가** — [[F-00 공통 플랫폼·도메인 확장]] (초기 구현(공통))
> **어디에 있나** — [[공통 계층]]: 도메인과 무관한 처리: 어댑터 인터페이스·레지스트리, RAG, LLM, 권고 공통, 챗봇
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/core/registry.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/registry.py) (27줄)
- 계층: [[공통 계층]]
- 기능: [[F-00 공통 플랫폼·도메인 확장]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2ecore_2eregistry["core.registry"]:::me
    n_app_2eapi_2eroutes["api.routes"]:::api --> n_app_2ecore_2eregistry
    n_app_2edomains["domains"]:::code --> n_app_2ecore_2eregistry
    n_app_2emain["main"]:::api --> n_app_2ecore_2eregistry
    n_scripts_2ecompare_5fguide_5ftime_5fbasis["compare_guide_time_basis"]:::code --> n_app_2ecore_2eregistry
    n_app_2ecore_2eregistry --> n_app_2ecore_2edomain["core.domain"]:::code
    tests_n["테스트 7개가 import"]:::more -.-> n_app_2ecore_2eregistry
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
- 이 파일을 쓰는 것: [[app.api.routes]] · [[app.domains]] · [[app.main]] · [[scripts.compare_guide_time_basis]]

## 이 파일을 import하는 테스트

[[tests.test_chat]] · [[tests.test_chat_drift]] · [[tests.test_chat_router_llm]] · [[tests.test_guide]] · [[tests.test_guide_walk]] · [[tests.test_optimize]] · [[tests.test_review_fixes]]

## 주요 정의

- class [`DomainRegistry`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/registry.py#L10)
    - [register](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/registry.py#L14) · [get](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/registry.py#L19) · [all](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/registry.py#L22)
