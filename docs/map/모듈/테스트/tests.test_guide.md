---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_guide.py"
owners:
  - "오정훈"
  - "박성훈"
features:
  - "F-25"
  - "F-28"
  - "F-29"
aliases:
  - "test_guide.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-25"
  - "feature/F-28"
  - "feature/F-29"
  - "owner/오정훈"
  - "owner/박성훈"
---

# tests.test_guide

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈) · [[F-28 버스 길안내 (챗봇)]] (오정훈) · [[F-29 노선 정보 안내 (챗봇)]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]], [[박성훈]]

- 원문: [tests/test_guide.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py) (594줄)
- 계층: [[테스트]]
- 기능: [[F-25 배차 상담 챗봇]] · [[F-28 버스 길안내 (챗봇)]] · [[F-29 노선 정보 안내 (챗봇)]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fguide["tests.test_guide"]:::me
    n_tests_2etest_5fguide --> n_app_2ecore_2eagent["core.agent"]:::code
    n_tests_2etest_5fguide --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_tests_2etest_5fguide --> n_app_2edomains_2ebus_2eguide["bus.guide"]:::code
    tests_n["테스트 1개가 import"]:::more -.-> n_tests_2etest_5fguide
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
- `GET /api/bus/routes/{route}/info` → [[app.domains.bus.adapter]] [`route_info_api`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L488)
- `GET /api/bus/stops/search` → [[app.domains.bus.adapter]] [`stop_search`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L484)
- `POST /api/bus/guide` → [[app.domains.bus.adapter]] [`guide_route`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L492)
- `POST /api/{domain}/chat` → [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L131)

## 의존

- 이 파일이 쓰는 것: [[app.core.agent]] · [[app.core.registry]] · [[app.domains.bus.guide]]

## 이 파일을 import하는 테스트

[[tests.test_chat_note]]

## 테스트 함수 (37개)

- `test_guide_direct_route`
- `test_guide_from_current_location_picks_near_stop`
- `test_guide_far_location_is_flagged_and_walk_not_counted`
- `test_guide_transfer_between_routes`
- `test_guide_unknown_stop_and_missing_origin`
- `test_stop_search_and_limit`
- `test_chat_guide_with_location`
- `test_chat_guide_from_here_without_location_flags_it`
- `test_chat_guide_asks_for_origin_without_location`
- `test_guide_keywords_and_places`
- `test_llm_note_is_appended_under_template`
- `test_llm_note_with_invented_number_is_rejected`
- `test_llm_failure_falls_back_to_template`
- `test_guide_date_out_of_range_falls_back_to_same_weekday`
- `test_route_info_api`
- `test_chat_route_info`
- `test_route_info_does_not_steal_other_intents`
- `test_chat_guide_here_overrides_origin_from_history`
- `test_guide_uses_routes_without_prediction`
- `test_stop_name_matching_rules`
- `test_ride_time_follows_timetable_by_hour`
- `test_ride_time_ignores_broken_timetable`
- `test_departure_hour_goes_back_by_time_from_terminal`
- `test_departure_hour_estimates_from_run_minutes_without_timetable`
- `test_guide_reads_congestion_of_bus_that_left_terminal_earlier`
- `test_chat_guide_marks_start_hour_when_bus_left_terminal_earlier`
- `test_chat_guide_no_start_hour_note_near_terminal`
- `test_chat_guide_start_hour_none_has_no_note`
- `test_guide_second_leg_is_boarded_later`
- `test_leg_after_midnight_reads_next_day`
- `test_guide_waits_for_first_bus_when_it_comes_soon`
- `test_first_bus_counted_in_next_hour_is_not_dropped`
- `test_route_is_dropped_after_last_bus_passed_the_stop`
- `test_last_bus_still_coming_at_a_far_stop_is_kept`
- `test_night_bus_runs_across_midnight`
- `test_night_bus_first_arrival_after_midnight_is_waited_for`
- `test_unknown_last_bus_time_keeps_the_route`

## 주요 정의

- def [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L11)
- def [`stops_of`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L16)
- def [`test_guide_direct_route`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L24)
- def [`test_guide_from_current_location_picks_near_stop`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L37)
- def [`test_guide_far_location_is_flagged_and_walk_not_counted`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L47)
- def [`test_guide_transfer_between_routes`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L56)
- def [`test_guide_unknown_stop_and_missing_origin`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L71)
- def [`test_stop_search_and_limit`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L80)
- def [`test_chat_guide_with_location`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L93)
- def [`test_chat_guide_from_here_without_location_flags_it`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L106)
- def [`test_chat_guide_asks_for_origin_without_location`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L114)
- def [`test_guide_keywords_and_places`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L121)
- class [`FakeAdapter`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L135)
    - [targets](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L137) · [route_names](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L140) · [predict](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L143)
- def [`test_llm_note_is_appended_under_template`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L153)
- def [`test_llm_note_with_invented_number_is_rejected`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L161)
- def [`test_llm_failure_falls_back_to_template`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L169)
- def [`test_guide_date_out_of_range_falls_back_to_same_weekday`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L181)
- def [`test_route_info_api`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L195)
- def [`test_chat_route_info`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L203)
- def [`test_route_info_does_not_steal_other_intents`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L212)
- def [`test_chat_guide_here_overrides_origin_from_history`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L222)
- def [`test_guide_uses_routes_without_prediction`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L252)
- def [`test_stop_name_matching_rules`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L286)
- def [`test_ride_time_follows_timetable_by_hour`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L317)
- def [`test_ride_time_ignores_broken_timetable`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L331)
- def [`test_departure_hour_goes_back_by_time_from_terminal`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L348)
- def [`test_departure_hour_estimates_from_run_minutes_without_timetable`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L360)
- def [`test_guide_reads_congestion_of_bus_that_left_terminal_earlier`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L373)
- def [`test_chat_guide_marks_start_hour_when_bus_left_terminal_earlier`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L388)
- def [`test_chat_guide_no_start_hour_note_near_terminal`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L401)
- def [`test_chat_guide_start_hour_none_has_no_note`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L412)
- def [`test_guide_second_leg_is_boarded_later`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L435)
- def [`test_leg_after_midnight_reads_next_day`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L457)
- def [`test_guide_waits_for_first_bus_when_it_comes_soon`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L487)
- def [`test_first_bus_counted_in_next_hour_is_not_dropped`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L504)
- def [`test_route_is_dropped_after_last_bus_passed_the_stop`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L531)
- def [`test_last_bus_still_coming_at_a_far_stop_is_kept`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L543)
- def [`test_night_bus_runs_across_midnight`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L556)
- def [`test_night_bus_first_arrival_after_midnight_is_waited_for`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L572)
- def [`test_unknown_last_bus_time_keeps_the_route`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_guide.py#L588)
- 그 밖에 내부 함수(`_`로 시작) 2개
