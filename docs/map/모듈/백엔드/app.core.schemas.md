---
generated: dispatch-ai-vault
kind: "모듈"
layer: "공통 계층"
source: "app/core/schemas.py"
owners:
  - "오정훈"
  - "김주혜"
  - "박성훈"
features:
  - "F-25"
aliases:
  - "schemas.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/공통"
  - "feature/F-25"
  - "owner/오정훈"
  - "owner/김주혜"
---

# app.core.schemas

> [!info] 이 파일 한눈에
> **하는 일** — 공통 요청·응답 스키마 (Ask·Chat·Review 등)
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[공통 계층]]: 도메인과 무관한 처리: 어댑터 인터페이스·레지스트리, RAG, LLM, 권고 공통, 챗봇
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]], [[김주혜]], [[박성훈]]

- 원문: [app/core/schemas.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py) (120줄)
- 계층: [[공통 계층]]
- 기능: [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[김주혜]], [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2ecore_2eschemas["core.schemas"]:::me
    n_app_2eapi_2eroutes["api.routes"]:::api --> n_app_2ecore_2eschemas
    n_app_2ecore_2erag["core.rag"]:::code --> n_app_2ecore_2eschemas
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2ecore_2eschemas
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
- 이 파일을 쓰는 것: [[app.api.routes]] · [[app.core.rag]] · [[app.domains.bus.adapter]]

## 쓰는 설정값

`CHAT_HISTORY_ITEM_MAX` · `CHAT_HISTORY_MAX` · `CHAT_MESSAGE_MAX` · `DEFAULT_EMBEDDING` · `DEFAULT_LLM` · `RAG_TOP_K` — [[설정값 보기]]

## 주요 정의

- class [`LLMOptions`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L23)
- class [`AskRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L29)
- class [`ReviewRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L35)
- class [`ChatTurn`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L45)
- class [`ChatLocation`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L50)
- class [`ChatFeedbackRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L55)
- class [`ChatFeedbackResponse`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L59)
- class [`ChatFeedbackItem`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L65)
- class [`ChatFeedbackList`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L73)
- class [`ChatRequest`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L78)
- class [`ChatToolCall`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L88)
- class [`ChatSource`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L94)
- class [`ChatResponse`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/schemas.py#L104)
