---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_chat.py"
owners:
  - "오정훈"
features:
  - "F-02"
  - "F-12"
  - "F-13"
  - "F-25"
aliases:
  - "test_chat.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-02"
  - "feature/F-12"
  - "feature/F-13"
  - "feature/F-25"
  - "owner/오정훈"
---

# tests.test_chat

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-02 승객 수 예측]] (초기 구현(공통)) · [[F-12 배차간격 변경 시뮬레이션]] (박성훈) · [[F-13 전 노선 배차 최적화 알고리즘]] (박성훈) · [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[박성훈]], [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_chat.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py) (218줄)
- 계층: [[테스트]]
- 기능: [[F-02 승객 수 예측]] · [[F-12 배차간격 변경 시뮬레이션]] · [[F-13 전 노선 배차 최적화 알고리즘]] · [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fchat["tests.test_chat"]:::me
    n_tests_2etest_5fchat --> n_app_2ecore_2eagent["core.agent"]:::code
    n_tests_2etest_5fchat --> n_app_2ecore_2eregistry["core.registry"]:::code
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
- `POST /api/bus/optimize` → [[app.domains.bus.adapter]] [`optimize_dispatch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L425)
- `POST /api/bus/simulate` → [[app.domains.bus.adapter]] [`simulate_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L421)
- `POST /api/{domain}/chat` → [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L131)
- `POST /api/{domain}/predict` → [[app.api.routes]] [`predict`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L77)

## 의존

- 이 파일이 쓰는 것: [[app.core.agent]] · [[app.core.registry]]

## 테스트 함수 (19개)

- `test_chat_predict_uses_numbers_from_predict`
- `test_chat_advise_has_sources`
- `test_chat_regulation_question_goes_to_ask`
- `test_chat_asks_back_when_value_missing`
- `test_chat_follow_up_keeps_route_and_date`
- `test_chat_follow_up_can_switch_to_advise`
- `test_chat_out_of_scope_calls_nothing`
- `test_chat_unknown_route_answers_with_reason`
- `test_chat_rejects_empty_and_too_long_message`
- `test_chat_not_implemented_domain`
- `test_classify_keywords`
- `test_extract_route_date_hour_interval`
- `test_verify_numbers_rejects_invented_values`
- `test_llm_rewrite_must_keep_recommendation_and_level`
- `test_chat_simulate_uses_numbers_from_simulate`
- `test_chat_simulate_interval_out_of_range_answers_with_reason`
- `test_chat_optimize_all_routes`
- `test_chat_optimize_asks_for_hours`
- `test_chat_passes_role_to_regulation_search`

## 주요 정의

- def [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L10)
- def [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L15)
- def [`test_chat_predict_uses_numbers_from_predict`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L25)
- def [`test_chat_advise_has_sources`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L38)
- def [`test_chat_regulation_question_goes_to_ask`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L45)
- def [`test_chat_asks_back_when_value_missing`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L52)
- def [`test_chat_follow_up_keeps_route_and_date`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L59)
- def [`test_chat_follow_up_can_switch_to_advise`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L68)
- def [`test_chat_out_of_scope_calls_nothing`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L77)
- def [`test_chat_unknown_route_answers_with_reason`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L86)
- def [`test_chat_rejects_empty_and_too_long_message`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L93)
- def [`test_chat_not_implemented_domain`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L98)
- def [`test_classify_keywords`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L107)
- def [`test_extract_route_date_hour_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L122)
- def [`test_verify_numbers_rejects_invented_values`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L138)
- def [`test_llm_rewrite_must_keep_recommendation_and_level`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L145)
- def [`test_chat_simulate_uses_numbers_from_simulate`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L162)
- def [`test_chat_simulate_interval_out_of_range_answers_with_reason`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L175)
- def [`test_chat_optimize_all_routes`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L183)
- def [`test_chat_optimize_asks_for_hours`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L193)
- def [`test_chat_passes_role_to_regulation_search`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat.py#L202)
