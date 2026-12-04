---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_optimize.py"
owners:
  - "박성훈"
features:
  - "F-12"
  - "F-13"
  - "F-24"
aliases:
  - "test_optimize.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-12"
  - "feature/F-13"
  - "feature/F-24"
  - "owner/박성훈"
---

# tests.test_optimize

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-12 배차간격 변경 시뮬레이션]] (박성훈) · [[F-13 전 노선 배차 최적화 알고리즘]] (박성훈) · [[F-24 최적화·챗봇 이력 DB]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[박성훈]], [[오정훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [tests/test_optimize.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py) (367줄)
- 계층: [[테스트]]
- 기능: [[F-12 배차간격 변경 시뮬레이션]] · [[F-13 전 노선 배차 최적화 알고리즘]] · [[F-24 최적화·챗봇 이력 DB]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5foptimize["tests.test_optimize"]:::me
    n_tests_2etest_5foptimize --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_tests_2etest_5foptimize --> n_app_2edb_2erepository["db.repository"]:::db
    n_tests_2etest_5foptimize --> n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::code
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
- `GET /api/bus/optimize/runs` → [[app.domains.bus.adapter]] [`optimize_runs`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L441)
- `POST /api/bus/optimize` → [[app.domains.bus.adapter]] [`optimize_dispatch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L425)
- `POST /api/bus/simulate` → [[app.domains.bus.adapter]] [`simulate_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L421)

## 의존

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.registry]] · [[app.db.repository]] · [[app.domains.bus.optimizer]]

## 테스트 함수 (21개)

- `test_on_road_equals_trips_times_run_time_when_steady`
- `test_adds_trips_until_overload_is_gone`
- `test_never_exceeds_fleet`
- `test_respects_interval_limits_and_reports_reason`
- `test_reports_fleet_limit`
- `test_keeps_current_when_not_crowded`
- `test_cut_never_makes_a_cell_crowded`
- `test_scarce_buses_go_to_the_more_crowded_hour`
- `test_cpsat_is_never_worse_than_greedy`
- `test_optimize_api`
- `test_optimize_api_rejects_bad_input`
- `test_service_minutes_counts_only_time_between_first_and_last_bus`
- `test_first_and_last_bus_hours_are_fixed_at_current_trips`
- `test_cut_stops_at_cut_floor`
- `test_optimize_works_without_db_and_says_not_saved`
- `test_optimize_saves_requested_hours_when_db_is_on`
- `test_optimize_runs_empty_without_db`
- `test_optimize_runs_rejects_bad_limit`
- `test_optimize_runs_says_503_when_db_drops`
- `test_adapter_methods_match_api`
- `test_same_optimization_run_is_not_saved_twice`

## 쓰는 설정값

`BUS_CAPACITY` · `BUS_OPT_WEIGHTS` · `CONGESTION_TARGET` — [[설정값 보기]]

## 주요 정의

- def [`test_on_road_equals_trips_times_run_time_when_steady`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L43)
- def [`test_adds_trips_until_overload_is_gone`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L50)
- def [`test_never_exceeds_fleet`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L63)
- def [`test_respects_interval_limits_and_reports_reason`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L77)
- def [`test_reports_fleet_limit`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L93)
- def [`test_keeps_current_when_not_crowded`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L107)
- def [`test_cut_never_makes_a_cell_crowded`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L124)
- def [`test_scarce_buses_go_to_the_more_crowded_hour`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L136)
- def [`test_cpsat_is_never_worse_than_greedy`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L148)
- def [`test_optimize_api`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L173)
- def [`test_optimize_api_rejects_bad_input`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L205)
- def [`test_service_minutes_counts_only_time_between_first_and_last_bus`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L213)
- def [`test_first_and_last_bus_hours_are_fixed_at_current_trips`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L225)
- def [`test_cut_stops_at_cut_floor`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L244)
- def [`test_optimize_works_without_db_and_says_not_saved`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L259)
- def [`test_optimize_saves_requested_hours_when_db_is_on`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L273)
- def [`test_optimize_runs_empty_without_db`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L295)
- def [`test_optimize_runs_rejects_bad_limit`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L303)
- def [`test_optimize_runs_says_503_when_db_drops`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L308)
- def [`test_adapter_methods_match_api`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L320)
- def [`test_same_optimization_run_is_not_saved_twice`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_optimize.py#L336)
- 그 밖에 내부 함수(`_`로 시작) 6개
