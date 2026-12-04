---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_chat_router_llm.py"
owners:
  - "오정훈"
features:
  - "F-25"
aliases:
  - "test_chat_router_llm.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-25"
  - "owner/오정훈"
---

# tests.test_chat_router_llm

> [!info] 이 파일 한눈에
> **하는 일** — 규칙이 모르는 질문만 LLM에게 물어 기능 고르기 (오정훈, 계획서 oh-evaluation.md Task E-3, llm_router=true)
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_chat_router_llm.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py) (106줄)
- 계층: [[테스트]]
- 기능: [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fchat_5frouter_5fllm["tests.test_chat_router_llm"]:::me
    n_tests_2etest_5fchat_5frouter_5fllm --> n_app_2ecore_2eagent["core.agent"]:::code
    n_tests_2etest_5fchat_5frouter_5fllm --> n_app_2ecore_2eregistry["core.registry"]:::code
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

- `GET /api/bus/meta` → [[app.domains.bus.adapter]] [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L336)
- `POST /api/{domain}/chat` → [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L131)

## 의존

- 이 파일이 쓰는 것: [[app.core.agent]] · [[app.core.registry]]

## 테스트 함수 (10개)

- `test_rule_does_not_know_this_sentence`
- `test_off_by_default_llm_is_not_called`
- `test_unknown_sentence_is_routed_by_llm_and_numbers_come_from_the_tool`
- `test_known_sentence_never_asks_llm`
- `test_labels_outside_the_allowed_list_fall_back_to_the_rule`
- `test_llm_failure_does_not_break_the_answer`
- `test_missing_values_are_asked_back_not_guessed`
- `test_instruction_inside_the_question_cannot_pick_an_unlisted_function`
- `test_route_label_reads_only_listed_names`
- `test_chat_api_passes_the_option`

## 주요 정의

- def [`unknown`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L18)
- def [`bus`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L25)
- def [`llm`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L31)
- def [`test_rule_does_not_know_this_sentence`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L45)
- def [`test_off_by_default_llm_is_not_called`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L49)
- def [`test_unknown_sentence_is_routed_by_llm_and_numbers_come_from_the_tool`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L54)
- def [`test_known_sentence_never_asks_llm`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L64)
- def [`test_labels_outside_the_allowed_list_fall_back_to_the_rule`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L71)
- def [`test_llm_failure_does_not_break_the_answer`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L78)
- def [`test_missing_values_are_asked_back_not_guessed`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L84)
- def [`test_instruction_inside_the_question_cannot_pick_an_unlisted_function`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L90)
- def [`test_route_label_reads_only_listed_names`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L96)
- def [`test_chat_api_passes_the_option`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_router_llm.py#L101)
