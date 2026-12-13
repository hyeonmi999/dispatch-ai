---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_chat_routing_f33.py"
owners:
  - "오정훈"
  - "김주혜"
features:
  - "F-25"
  - "F-33"
aliases:
  - "test_chat_routing_f33.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-25"
  - "feature/F-33"
  - "owner/오정훈"
  - "owner/김주혜"
---

# tests.test_chat_routing_f33

> [!info] 이 파일 한눈에
> **하는 일** — F-33에서 발견한 업무 표현과 범위 밖 추천의 재현·회귀 검사.
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈) · [[F-33 챗봇 채점 문제집]] (김주혜)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[오정훈]], [[김주혜]] · 커밋으로 고친 사람 [[오정훈]], [[김주혜]]

- 원문: [tests/test_chat_routing_f33.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_routing_f33.py) (147줄)
- 계층: [[테스트]]
- 기능: [[F-25 배차 상담 챗봇]] · [[F-33 챗봇 채점 문제집]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fchat_5frouting_5ff33["tests.test_chat_routing_f33"]:::me
    n_tests_2etest_5fchat_5frouting_5ff33 --> n_app_2ecore_2eagent["core.agent"]:::code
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

## 부르는 API

- `GET /api/bus/meta` → [[app.domains.bus.adapter]] [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L477)
- `POST /api/{domain}/chat` → [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L145)

## 의존

- 이 파일이 쓰는 것: [[app.core.agent]]

## 테스트 함수 (10개)

- `test_dispatch_expressions_keep_regulation_priority`
- `test_chat_understands_additional_vehicle_advice`
- `test_chat_understands_every_n_minutes_simulation`
- `test_route_number_does_not_make_unrelated_recommendation_dispatch`
- `test_review_regressions_in_dispatch_expressions`
- `test_dispatch_word_keeps_vehicle_expression`
- `test_recommend_without_route_is_not_dispatch`
- `test_broadened_words_do_not_steal_other_questions`
- `test_intended_broadened_expressions_still_route`
- `test_unrelated_headcount_is_not_a_followup`

## 주요 정의

- def [`test_dispatch_expressions_keep_regulation_priority`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_routing_f33.py#L19)
- def [`test_chat_understands_additional_vehicle_advice`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_routing_f33.py#L23)
- def [`test_chat_understands_every_n_minutes_simulation`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_routing_f33.py#L35)
- def [`test_route_number_does_not_make_unrelated_recommendation_dispatch`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_routing_f33.py#L49)
- def [`test_review_regressions_in_dispatch_expressions`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_routing_f33.py#L80)
- def [`test_dispatch_word_keeps_vehicle_expression`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_routing_f33.py#L97)
- def [`test_recommend_without_route_is_not_dispatch`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_routing_f33.py#L101)
- def [`test_broadened_words_do_not_steal_other_questions`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_routing_f33.py#L123)
- def [`test_intended_broadened_expressions_still_route`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_routing_f33.py#L135)
- def [`test_unrelated_headcount_is_not_a_followup`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_routing_f33.py#L139)
