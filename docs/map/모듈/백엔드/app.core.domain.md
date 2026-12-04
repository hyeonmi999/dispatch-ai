---
generated: dispatch-ai-vault
kind: "모듈"
layer: "공통 계층"
source: "app/core/domain.py"
owners:
  - "오정훈"
  - "박성훈"
features:
  - "F-00"
aliases:
  - "domain.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/공통"
  - "feature/F-00"
  - "owner/오정훈"
  - "owner/박성훈"
---

# app.core.domain

> [!info] 이 파일 한눈에
> **하는 일** — DomainAdapter 인터페이스와 미구현 도메인(NotImplementedDomain → 501)
> **어느 기능의 일부인가** — [[F-00 공통 플랫폼·도메인 확장]] (초기 구현(공통))
> **어디에 있나** — [[공통 계층]]: 도메인과 무관한 처리: 어댑터 인터페이스·레지스트리, RAG, LLM, 권고 공통, 챗봇
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[오정훈]], [[박성훈]]

- 원문: [app/core/domain.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py) (120줄)
- 계층: [[공통 계층]]
- 기능: [[F-00 공통 플랫폼·도메인 확장]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2ecore_2edomain["core.domain"]:::me
    n_app_2eapi_2eroutes["api.routes"]:::api --> n_app_2ecore_2edomain
    n_app_2ecore_2eagent["core.agent"]:::code --> n_app_2ecore_2edomain
    n_app_2ecore_2eregistry["core.registry"]:::code --> n_app_2ecore_2edomain
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2ecore_2edomain
    n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::code --> n_app_2ecore_2edomain
    n_app_2edomains_2ebus_2esimulator["bus.simulator"]:::code --> n_app_2ecore_2edomain
    n_app_2edomains_2efield_5fservice_2eadapter["field_service.adapter"]:::code --> n_app_2ecore_2edomain
    n_app_2edomains_2elogistics_2eadapter["logistics.adapter"]:::code --> n_app_2ecore_2edomain
    n_app_2emain["main"]:::api --> n_app_2ecore_2edomain
    n_app_2ecore_2edomain --> n_app_2ecore_2erag["core.rag"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.rag]]
- 이 파일을 쓰는 것: [[app.api.routes]] · [[app.core.agent]] · [[app.core.registry]] · [[app.domains.bus.adapter]] · [[app.domains.bus.optimizer]] · [[app.domains.bus.simulator]] · [[app.domains.field_service.adapter]] · [[app.domains.logistics.adapter]] · [[app.main]]

## 쓰는 설정값

`DOCS_DIR` — [[설정값 보기]]

## 주요 정의

- class [`DomainNotImplemented`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L23)
- class [`InvalidRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L32)
- class [`DomainAdapter`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L36)
    - [info](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L52) · [schemas](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L60) · [predict](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L67) · [advise](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L71) · [guide](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L74) · [simulate](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L78) · [optimize](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L82) · [drift](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L86) · [route_info](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L90) · [targets](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L94) · [route_names](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L98) · [router](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L102) · [startup](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L106)
- class [`NotImplementedDomain`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L110)
    - [predict](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L115) · [advise](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/domain.py#L118)
