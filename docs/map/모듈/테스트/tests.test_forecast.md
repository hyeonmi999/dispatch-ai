---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_forecast.py"
owners:
  - "박성훈"
  - "오정훈"
features:
  - "F-02"
aliases:
  - "test_forecast.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-02"
  - "owner/박성훈"
  - "owner/오정훈"
---

# tests.test_forecast

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-02 승객 수 예측]] (초기 구현(공통))
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]], [[오정훈]]

- 원문: [tests/test_forecast.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py) (225줄)
- 계층: [[테스트]]
- 기능: [[F-02 승객 수 예측]]
- 고친 사람 (커밋 많은 순): [[박성훈]], [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fforecast["tests.test_forecast"]:::me
    n_tests_2etest_5fforecast --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_tests_2etest_5fforecast --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_tests_2etest_5fforecast --> n_app_2edomains_2ebus_2efeatures["bus.features"]:::code
    n_tests_2etest_5fforecast --> n_app_2edomains_2ebus_2efleet["bus.fleet"]:::code
    n_tests_2etest_5fforecast --> n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.advisor]] · [[app.domains.bus.data]] · [[app.domains.bus.features]] · [[app.domains.bus.fleet]] · [[app.domains.bus.forecaster]]

## 테스트 함수 (15개)

- `test_time_ordered_split_no_leakage`
- `test_lags_only_use_values_at_least_21_days_old`
- `test_metrics_saved_with_baseline_and_improvement`
- `test_blank_source_day_is_missing_not_zero`
- `test_trips_source_skips_holiday_for_regular_day`
- `test_trips_source_for_holiday_uses_latest_sunday_or_holiday`
- `test_trips_source_keeps_latest_same_weekday_on_regular_weeks`
- `test_trips_source_falls_back_to_same_weekday_when_no_daytype_match`
- `test_load_profile_ignores_section_data_after_cutoff`
- `test_load_profile_fails_clearly_without_data_before_cutoff`
- `test_training_stopped_before_tree_cap`
- `test_forward_window_sums_following_hours_within_the_day`
- `test_departures_use_first_stops_only`
- `test_actual_congestion_is_observed_onboard_per_departure`
- `test_rule_advice_never_exceeds_authorized_buses`

## 쓰는 설정값

`BUS_CAPACITY` · `MODELS_DIR` · `PROCESSED_DIR` — [[설정값 보기]]

## 주요 정의

- def [`test_time_ordered_split_no_leakage`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L10)
- def [`test_lags_only_use_values_at_least_21_days_old`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L19)
- def [`test_metrics_saved_with_baseline_and_improvement`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L35)
- def [`test_blank_source_day_is_missing_not_zero`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L42)
- def [`test_trips_source_skips_holiday_for_regular_day`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L63)
- def [`test_trips_source_for_holiday_uses_latest_sunday_or_holiday`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L71)
- def [`test_trips_source_keeps_latest_same_weekday_on_regular_weeks`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L79)
- def [`test_trips_source_falls_back_to_same_weekday_when_no_daytype_match`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L86)
- def [`test_load_profile_ignores_section_data_after_cutoff`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L102)
- def [`test_load_profile_fails_clearly_without_data_before_cutoff`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L123)
- def [`test_training_stopped_before_tree_cap`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L131)
- def [`test_forward_window_sums_following_hours_within_the_day`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L140)
- def [`test_departures_use_first_stops_only`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L153)
- def [`test_actual_congestion_is_observed_onboard_per_departure`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L165)
- def [`test_rule_advice_never_exceeds_authorized_buses`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_forecast.py#L190)
- 그 밖에 내부 함수(`_`로 시작) 2개
