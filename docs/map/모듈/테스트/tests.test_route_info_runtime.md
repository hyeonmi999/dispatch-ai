---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_route_info_runtime.py"
owners:
  - "오정훈"
features:
  - "F-02"
  - "F-12"
  - "F-13"
  - "F-25"
  - "F-29"
aliases:
  - "test_route_info_runtime.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-02"
  - "feature/F-12"
  - "feature/F-13"
  - "feature/F-25"
  - "feature/F-29"
  - "owner/오정훈"
---

# tests.test_route_info_runtime

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-02 승객 수 예측]] (초기 구현(공통)) · [[F-12 배차간격 변경 시뮬레이션]] (박성훈) · [[F-13 전 노선 배차 최적화 알고리즘]] (박성훈) · [[F-25 배차 상담 챗봇]] (오정훈) · [[F-29 노선 정보 안내 (챗봇)]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[박성훈]], [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_route_info_runtime.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py) (364줄)
- 계층: [[테스트]]
- 기능: [[F-02 승객 수 예측]] · [[F-12 배차간격 변경 시뮬레이션]] · [[F-13 전 노선 배차 최적화 알고리즘]] · [[F-25 배차 상담 챗봇]] · [[F-29 노선 정보 안내 (챗봇)]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5froute_5finfo_5fruntime["tests.test_route_info_runtime"]:::me
    n_tests_2etest_5froute_5finfo_5fruntime --> n_app_2ecore_2eagent["core.agent"]:::code
    n_tests_2etest_5froute_5finfo_5fruntime --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_tests_2etest_5froute_5finfo_5fruntime --> n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code
    n_tests_2etest_5froute_5finfo_5fruntime --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_tests_2etest_5froute_5finfo_5fruntime --> n_app_2edomains_2ebus_2efeatures["bus.features"]:::code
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
- `GET /api/bus/routes/{route}/info` → [[app.domains.bus.adapter]] [`route_info_api`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L636)
- `POST /api/bus/optimize` → [[app.domains.bus.adapter]] [`optimize_dispatch`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L570)
- `POST /api/bus/simulate` → [[app.domains.bus.adapter]] [`simulate_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L566)
- `POST /api/{domain}/chat` → [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L145)

## 의존

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.agent]] · [[app.core.registry]] · [[app.domains.bus.adapter]] · [[app.domains.bus.advisor]] · [[app.domains.bus.features]]

## 테스트 함수 (17개)

- `test_without_table_route_info_keeps_fixed_runtime_only`
- `test_route_info_gives_hourly_runtime_of_plan_date`
- `test_answer_numbers_are_backed_by_run_range`
- `test_route_info_matches_simulation_and_optimization_on_plan_date`
- `test_route_info_uses_today_when_inside_forecast_range`
- `test_route_info_ignores_table_newer_than_planning_rule`
- `test_flat_hourly_runtime_has_no_longest_hour`
- `test_all_hours_measured_has_no_gap_note`
- `test_hours_without_buses_are_not_counted_as_unmeasured`
- `test_unknown_departures_fall_back_to_general_note`
- `test_unexpected_error_is_not_hidden`
- `test_day_without_departures_gives_no_hourly_runtime`
- `test_chatbot_route_info_uses_conversation_now`
- `test_route_info_without_model_or_without_table_gives_no_hourly_runtime`
- `test_plan_weekday_rule`
- `test_plan_weekday_gives_up_after_lookback`
- `test_hourly_run_uses_measured_hours_and_earliest_longest_hour`

## 쓰는 설정값

`BUS_RUNTIME_LAG_DAYS` · `BUS_RUNTIME_WEEKS` — [[설정값 보기]]

## 주요 정의

- def [`bus`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L47)
- def [`table_case`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L61)
- def [`test_without_table_route_info_keeps_fixed_runtime_only`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L86)
- def [`test_route_info_gives_hourly_runtime_of_plan_date`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L101)
- def [`test_answer_numbers_are_backed_by_run_range`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L127)
- def [`test_route_info_matches_simulation_and_optimization_on_plan_date`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L137)
- def [`test_route_info_uses_today_when_inside_forecast_range`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L156)
- def [`test_route_info_ignores_table_newer_than_planning_rule`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L181)
- def [`test_flat_hourly_runtime_has_no_longest_hour`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L194)
- def [`test_all_hours_measured_has_no_gap_note`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L210)
- def [`test_hours_without_buses_are_not_counted_as_unmeasured`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L222)
- def [`test_unknown_departures_fall_back_to_general_note`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L238)
- def [`test_unexpected_error_is_not_hidden`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L253)
- def [`test_day_without_departures_gives_no_hourly_runtime`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L266)
- def [`test_chatbot_route_info_uses_conversation_now`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L278)
- def [`test_route_info_without_model_or_without_table_gives_no_hourly_runtime`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L292)
- def [`test_plan_weekday_rule`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L315)
- def [`test_plan_weekday_gives_up_after_lookback`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L338)
- def [`test_hourly_run_uses_measured_hours_and_earliest_longest_hour`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_route_info_runtime.py#L355)
- 그 밖에 내부 함수(`_`로 시작) 5개
