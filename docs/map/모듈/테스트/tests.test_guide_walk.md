---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_guide_walk.py"
owners:
  - "오정훈"
features:
  - "F-25"
  - "F-28"
aliases:
  - "test_guide_walk.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-25"
  - "feature/F-28"
  - "owner/오정훈"
---

# tests.test_guide_walk

> [!info] 이 파일 한눈에
> **하는 일** — 길안내의 걷는 구간 안내 (오정훈, 계획서 oh-evaluation.md Task E-13)
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈) · [[F-28 버스 길안내 (챗봇)]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_guide_walk.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py) (234줄)
- 계층: [[테스트]]
- 기능: [[F-25 배차 상담 챗봇]] · [[F-28 버스 길안내 (챗봇)]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fguide_5fwalk["tests.test_guide_walk"]:::me
    n_tests_2etest_5fguide_5fwalk --> n_app_2ecore_2eagent["core.agent"]:::code
    n_tests_2etest_5fguide_5fwalk --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_tests_2etest_5fguide_5fwalk --> n_app_2edomains_2ebus_2eguide["bus.guide"]:::code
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
- `GET /api/bus/routes/{route}/geometry` → [[app.domains.bus.adapter]] [`geometry`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L348)
- `POST /api/bus/guide` → [[app.domains.bus.adapter]] [`guide_route`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L492)

## 의존

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.agent]] · [[app.core.registry]] · [[app.domains.bus.guide]]

## 테스트 함수 (10개)

- `test_direction_is_one_of_eight`
- `test_direction_is_not_given_for_a_few_steps`
- `test_walk_to_boarding_stop_is_told_apart_from_nearest_stop`
- `test_transfer_walk_starts_from_the_stop_where_you_got_off`
- `test_far_from_any_stop_says_walk_time_is_not_counted`
- `test_bus_going_to_a_place_is_a_guide_question`
- `test_places_are_read_from_bus_going_to_question`
- `test_guide_api_keeps_walk_fields`
- `test_named_stops_close_together_get_walk_and_bus`
- `test_same_name_origin_is_picked_by_current_location`

## 쓰는 설정값

`GUIDE_WALK_M_PER_MIN` — [[설정값 보기]]

## 주요 정의

- def [`bus`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py#L23)
- def [`test_direction_is_one_of_eight`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py#L48)
- def [`test_direction_is_not_given_for_a_few_steps`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py#L53)
- def [`test_walk_to_boarding_stop_is_told_apart_from_nearest_stop`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py#L59)
- def [`test_transfer_walk_starts_from_the_stop_where_you_got_off`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py#L104)
- def [`test_far_from_any_stop_says_walk_time_is_not_counted`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py#L128)
- def [`test_bus_going_to_a_place_is_a_guide_question`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py#L160)
- def [`test_places_are_read_from_bus_going_to_question`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py#L164)
- def [`test_guide_api_keeps_walk_fields`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py#L168)
- def [`test_named_stops_close_together_get_walk_and_bus`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py#L184)
- def [`test_same_name_origin_is_picked_by_current_location`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide_walk.py#L205)
- 그 밖에 내부 함수(`_`로 시작) 3개
