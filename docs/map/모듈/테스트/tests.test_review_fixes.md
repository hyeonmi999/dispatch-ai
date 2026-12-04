---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_review_fixes.py"
owners:
  - "오정훈"
features:
  - "F-05"
  - "F-25"
  - "F-28"
  - "F-36"
aliases:
  - "test_review_fixes.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-05"
  - "feature/F-25"
  - "feature/F-28"
  - "feature/F-36"
  - "owner/오정훈"
---

# tests.test_review_fixes

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통)) · [[F-25 배차 상담 챗봇]] (오정훈) · [[F-28 버스 길안내 (챗봇)]] (오정훈) · [[F-36 법규 문서 관리 백오피스]] (김주혜)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[오정훈]], [[김주혜]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_review_fixes.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py) (417줄)
- 계층: [[테스트]]
- 기능: [[F-05 법규 질의응답 (RAG)]] · [[F-25 배차 상담 챗봇]] · [[F-28 버스 길안내 (챗봇)]] · [[F-36 법규 문서 관리 백오피스]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5freview_5ffixes["tests.test_review_fixes"]:::me
    n_tests_2etest_5freview_5ffixes --> n_app_2ecore_2eagent["core.agent"]:::code
    n_tests_2etest_5freview_5ffixes --> n_app_2ecore_2erag["core.rag"]:::code
    n_tests_2etest_5freview_5ffixes --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_tests_2etest_5freview_5ffixes --> n_app_2edb_2erepository["db.repository"]:::db
    n_tests_2etest_5freview_5ffixes --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_tests_2etest_5freview_5ffixes --> n_app_2edomains_2ebus_2eguide["bus.guide"]:::code
    n_tests_2etest_5freview_5ffixes --> n_app_2edomains_2ebus_2eschemas["bus.schemas"]:::code
    n_tests_2etest_5freview_5ffixes --> n_tests_2etest_5fbus_5fdocuments["tests.test_bus_documents"]:::code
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

- `GET /api/bus/documents` → [[app.domains.bus.adapter]] [`list_documents`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L311)
- `GET /api/bus/meta` → [[app.domains.bus.adapter]] [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L336)
- `GET /api/bus/routes/{route}/geometry` → [[app.domains.bus.adapter]] [`geometry`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L348)
- `POST /api/bus/documents` → [[app.domains.bus.adapter]] [`create_document`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L316)
- `POST /api/bus/guide` → [[app.domains.bus.adapter]] [`guide_route`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L492)

## 의존

- 이 파일이 쓰는 것: [[app.core.agent]] · [[app.core.rag]] · [[app.core.registry]] · [[app.db.repository]] · [[app.domains.bus.advisor]] · [[app.domains.bus.guide]] · [[app.domains.bus.schemas]] · [[tests.test_bus_documents]]

## 테스트 함수 (21개)

- `test_polite_ending_is_not_a_regulation_keyword`
- `test_interval_after_hour_is_kept`
- `test_night_hour_and_day_after_tomorrow`
- `test_route_names_that_are_not_plain_numbers`
- `test_places_ignore_time_words_and_function_words`
- `test_unrelated_question_is_out_of_scope_even_with_history`
- `test_small_talk_after_guide_is_not_answered_as_guide`
- `test_place_name_with_bus_word_answers_guide_clarification`
- `test_guide_does_not_reuse_date_and_hour_from_other_questions`
- `test_invalid_value_from_feature_is_answered_not_raised`
- `test_location_is_not_stored_in_chat_log`
- `test_route_info_for_route_with_missing_fields`
- `test_option_with_unpredicted_leg_is_not_called_less_crowded`
- `test_rewrite_numbers_must_keep_value_unit_order_and_label`
- `test_rewrite_meaning_rejects_negation_and_contradiction`
- `test_rewrite_checks_reject_issue_21_sentences`
- `test_guide_from_location_next_to_destination_says_walk`
- `test_same_name_stops_far_apart_use_the_one_near_the_other_end`
- `test_same_name_falls_back_to_a_place_that_has_a_route`
- `test_walk_answer_keeps_same_name_and_history_notes`
- `test_role_search_embeds_the_question_once`

## 주요 정의

- def [`bus`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L17)
- def [`sample`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L22)
- def [`test_polite_ending_is_not_a_regulation_keyword`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L31)
- def [`test_interval_after_hour_is_kept`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L48)
- def [`test_night_hour_and_day_after_tomorrow`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L54)
- def [`test_route_names_that_are_not_plain_numbers`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L60)
- def [`test_places_ignore_time_words_and_function_words`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L70)
- def [`test_unrelated_question_is_out_of_scope_even_with_history`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L86)
- def [`test_small_talk_after_guide_is_not_answered_as_guide`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L99)
- def [`test_place_name_with_bus_word_answers_guide_clarification`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L109)
- def [`test_guide_does_not_reuse_date_and_hour_from_other_questions`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L118)
- def [`test_invalid_value_from_feature_is_answered_not_raised`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L131)
- def [`test_location_is_not_stored_in_chat_log`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L137)
- def [`test_route_info_for_route_with_missing_fields`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L147)
- def [`test_option_with_unpredicted_leg_is_not_called_less_crowded`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L169)
- def [`test_rewrite_numbers_must_keep_value_unit_order_and_label`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L205)
- def [`test_rewrite_meaning_rejects_negation_and_contradiction`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L224)
- def [`test_rewrite_checks_reject_issue_21_sentences`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L246)
- def [`test_guide_from_location_next_to_destination_says_walk`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L289)
- def [`test_same_name_stops_far_apart_use_the_one_near_the_other_end`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L319)
- def [`test_same_name_falls_back_to_a_place_that_has_a_route`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L349)
- def [`test_walk_answer_keeps_same_name_and_history_notes`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L365)
- def [`test_role_search_embeds_the_question_once`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_review_fixes.py#L392)
- 그 밖에 내부 함수(`_`로 시작) 1개
