---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_runtime.py"
owners:
  - "박성훈"
features:
  - "F-04"
  - "F-12"
  - "F-13"
  - "F-14"
  - "P-7"
aliases:
  - "test_runtime.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-04"
  - "feature/F-12"
  - "feature/F-13"
  - "feature/F-14"
  - "feature/P-7"
  - "owner/박성훈"
---

# tests.test_runtime

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-04 규칙 기반 배차 권고]] (초기 구현(공통)) · [[F-12 배차간격 변경 시뮬레이션]] (박성훈) · [[F-13 전 노선 배차 최적화 알고리즘]] (박성훈) · [[F-14 배차 방식 성능 비교]] (박성훈) · [[P-7 시간대별 운행시간]] (박성훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [tests/test_runtime.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py) (399줄)
- 계층: [[테스트]]
- 기능: [[F-04 규칙 기반 배차 권고]] · [[F-12 배차간격 변경 시뮬레이션]] · [[F-13 전 노선 배차 최적화 알고리즘]] · [[F-14 배차 방식 성능 비교]] · [[P-7 시간대별 운행시간]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fruntime["tests.test_runtime"]:::me
    n_tests_2etest_5fruntime --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_tests_2etest_5fruntime --> n_app_2edomains_2ebus_2ebacktest["bus.backtest"]:::code
    n_tests_2etest_5fruntime --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_tests_2etest_5fruntime --> n_app_2edomains_2ebus_2efleet["bus.fleet"]:::code
    n_tests_2etest_5fruntime --> n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::code
    n_tests_2etest_5fruntime --> n_app_2edomains_2ebus_2eruntime["bus.runtime"]:::code
    n_tests_2etest_5fruntime --> n_app_2edomains_2ebus_2esimulator["bus.simulator"]:::code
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
- `POST /api/bus/optimize` → [[app.domains.bus.adapter]] [`optimize_dispatch`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L570)
- `POST /api/bus/simulate` → [[app.domains.bus.adapter]] [`simulate_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L566)
- `POST /api/{domain}/advise` → [[app.api.routes]] [`advise`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L126)

## 의존

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.registry]] · [[app.domains.bus.backtest]] · [[app.domains.bus.data]] · [[app.domains.bus.fleet]] · [[app.domains.bus.optimizer]] · [[app.domains.bus.runtime]] · [[app.domains.bus.simulator]]

## 테스트 함수 (21개)

- `test_same_value_profile_equals_fixed_run_minutes`
- `test_longer_run_at_departure_hour_needs_more_buses`
- `test_fleet_need_uses_profile_from_state`
- `test_cpsat_respects_fleet_with_profile`
- `test_trip_uses_value_of_hour_when_bus_reaches_segment`
- `test_trip_crosses_midnight`
- `test_trip_fills_missing_hour_with_daily_mean_and_skips_no_departure`
- `test_daily_trips_fills_missing_segment_row_from_earlier_day_only`
- `test_table_uses_only_days_up_to_asof_and_lookup_lags_21_days`
- `test_table_drops_cells_with_too_few_days`
- `test_sample_data_has_no_table_and_keeps_fixed_run`
- `test_optimize_same_with_flat_table_and_more_buses_with_slow_table`
- `test_profile_marks_filled_hours_and_rationale_does_not_call_them_measured`
- `test_simulate_and_optimize_report_runtime_source`
- `test_backtest_without_table_does_not_overwrite_committed_result`
- `test_disable_runtime_table_falls_back_to_fixed_run`
- `test_daily_trips_fills_missing_last_segment_from_earlier_day`
- `test_daily_trips_one_longer_day_or_shorter_route_does_not_spread`
- `test_runtime_table_reads_real_parquet_and_ignores_broken_file`
- `test_late_departures_cross_midnight_in_bus_count`
- `test_table_quantile_option_keeps_median_default_and_goes_up`

## 쓰는 설정값

`BACKTEST_RESULT_PATH` · `BUS_CAPACITY` · `BUS_OPT_WEIGHTS` · `BUS_RUNTIME_LAG_DAYS` · `BUS_RUNTIME_WEEKS` · `CONGESTION_TARGET` — [[설정값 보기]]

## 주요 정의

- def [`test_same_value_profile_equals_fixed_run_minutes`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L15)
- def [`test_longer_run_at_departure_hour_needs_more_buses`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L27)
- def [`test_fleet_need_uses_profile_from_state`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L41)
- def [`test_cpsat_respects_fleet_with_profile`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L55)
- def [`test_trip_uses_value_of_hour_when_bus_reaches_segment`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L91)
- def [`test_trip_crosses_midnight`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L101)
- def [`test_trip_fills_missing_hour_with_daily_mean_and_skips_no_departure`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L108)
- def [`test_daily_trips_fills_missing_segment_row_from_earlier_day_only`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L126)
- def [`test_table_uses_only_days_up_to_asof_and_lookup_lags_21_days`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L151)
- def [`test_table_drops_cells_with_too_few_days`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L166)
- def [`bus`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L189)
- def [`test_sample_data_has_no_table_and_keeps_fixed_run`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L202)
- def [`test_optimize_same_with_flat_table_and_more_buses_with_slow_table`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L209)
- def [`test_profile_marks_filled_hours_and_rationale_does_not_call_them_measured`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L230)
- def [`test_simulate_and_optimize_report_runtime_source`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L259)
- def [`test_backtest_without_table_does_not_overwrite_committed_result`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L291)
- def [`test_disable_runtime_table_falls_back_to_fixed_run`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L305)
- def [`test_daily_trips_fills_missing_last_segment_from_earlier_day`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L322)
- def [`test_daily_trips_one_longer_day_or_shorter_route_does_not_spread`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L334)
- def [`test_runtime_table_reads_real_parquet_and_ignores_broken_file`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L357)
- def [`test_late_departures_cross_midnight_in_bus_count`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L376)
- def [`test_table_quantile_option_keeps_median_default_and_goes_up`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_runtime.py#L390)
- 그 밖에 내부 함수(`_`로 시작) 4개
