---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_traffic.py"
owners:
  - "박성훈"
features:
  - "P-9"
aliases:
  - "test_traffic.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/P-9"
  - "owner/박성훈"
---

# tests.test_traffic

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[P-9 실시간 사고·정체 알림]] (박성훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [tests/test_traffic.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py) (447줄)
- 계층: [[테스트]]
- 기능: [[P-9 실시간 사고·정체 알림]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5ftraffic["tests.test_traffic"]:::me
    n_tests_2etest_5ftraffic --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_tests_2etest_5ftraffic --> n_app_2edomains_2ebus_2etopis["bus.topis"]:::code
    n_tests_2etest_5ftraffic --> n_app_2edomains_2ebus_2etraffic["bus.traffic"]:::code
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

- `GET /api/bus/traffic/alerts` → [[app.domains.bus.adapter]] [`traffic_alerts`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L645)
- `GET /api/bus/traffic/snapshots` → [[app.domains.bus.adapter]] [`traffic_snapshots`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L652)

## 의존

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.registry]] · [[app.domains.bus.topis]] · [[app.domains.bus.traffic]]

## 테스트 함수 (32개)

- `test_tm_origin_and_round_trip`
- `test_tm_matches_real_topis_points`
- `test_parse_ok_empty_and_error`
- `test_client_without_key_does_not_call`
- `test_timeout_becomes_topis_error_without_key_in_message`
- `test_httpx_request_log_is_silenced_even_when_script_logs_info`
- `test_route_incidents_near_link_active_and_long_term`
- `test_incident_time_formats`
- `test_extra_minutes_and_low_coverage`
- `test_fleet_check_warns_when_extra_exceeds_authorized`
- `test_slow_warning_is_15_percent_of_usual_run`
- `test_live_builds_alert_saves_snapshot_and_replays`
- `test_live_reuses_cache`
- `test_failed_links_warn_and_skip_estimate`
- `test_without_tables_only_incidents`
- `test_without_segment_table_warns_and_skips_band`
- `test_replay_rejects_bad_names`
- `test_api_live_without_key_is_503`
- `test_api_replay_snapshot_and_errors`
- `test_match_route_keeps_same_direction_links_only`
- `test_assign_segments_splits_links_and_keeps_direction`
- `test_segment_speeds_weights_by_length_and_skips_missing`
- `test_slow_links_only_below_two_thirds_and_most_delay_first`
- `test_overdue_incident_still_listed_is_kept_and_flagged`
- `test_missing_clear_time_means_end_of_that_day_not_midnight`
- `test_not_yet_started_incident_is_skipped`
- `test_bad_coordinates_are_dropped_not_matched_to_every_route`
- `test_parse_non_numeric_total_count_falls_back_to_row_count`
- `test_live_runs_one_fetch_at_a_time`
- `test_fetch_stops_waiting_at_deadline_and_uses_received_links`
- `test_mask_hides_key_anywhere_in_url`
- `test_timeout_error_has_no_cause_with_key`

## 쓰는 설정값

`TOPIS_LINK_SPEED` · `TOPIS_ROUTE_LINKS` · `TOPIS_ROUTE_SEGMENTS` — [[설정값 보기]]

## 주요 정의

- def [`acc_row`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L30)
- def [`test_tm_origin_and_round_trip`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L51)
- def [`test_tm_matches_real_topis_points`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L57)
- def [`test_parse_ok_empty_and_error`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L64)
- def [`test_client_without_key_does_not_call`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L77)
- def [`test_timeout_becomes_topis_error_without_key_in_message`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L83)
- def [`test_httpx_request_log_is_silenced_even_when_script_logs_info`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L95)
- def [`test_route_incidents_near_link_active_and_long_term`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L108)
- def [`test_incident_time_formats`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L121)
- def [`test_extra_minutes_and_low_coverage`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L132)
- def [`test_fleet_check_warns_when_extra_exceeds_authorized`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L141)
- def [`test_slow_warning_is_15_percent_of_usual_run`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L150)
- class [`FakeClient`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L165)
    - [call](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L172)
- def [`alerts`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L190)
- def [`test_live_builds_alert_saves_snapshot_and_replays`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L203)
- def [`test_live_reuses_cache`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L225)
- def [`test_failed_links_warn_and_skip_estimate`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L232)
- def [`test_without_tables_only_incidents`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L239)
- def [`test_without_segment_table_warns_and_skips_band`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L246)
- def [`test_replay_rejects_bad_names`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L253)
- def [`bus_adapter`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L263)
- def [`test_api_live_without_key_is_503`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L271)
- def [`test_api_replay_snapshot_and_errors`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L277)
- def [`test_match_route_keeps_same_direction_links_only`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L308)
- def [`test_assign_segments_splits_links_and_keeps_direction`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L331)
- def [`test_segment_speeds_weights_by_length_and_skips_missing`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L346)
- def [`test_slow_links_only_below_two_thirds_and_most_delay_first`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L356)
- def [`test_overdue_incident_still_listed_is_kept_and_flagged`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L369)
- def [`test_missing_clear_time_means_end_of_that_day_not_midnight`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L378)
- def [`test_not_yet_started_incident_is_skipped`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L390)
- def [`test_bad_coordinates_are_dropped_not_matched_to_every_route`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L396)
- def [`test_parse_non_numeric_total_count_falls_back_to_row_count`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L403)
- def [`test_live_runs_one_fetch_at_a_time`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L410)
- def [`test_fetch_stops_waiting_at_deadline_and_uses_received_links`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L423)
- def [`test_mask_hides_key_anywhere_in_url`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L434)
- def [`test_timeout_error_has_no_cause_with_key`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_traffic.py#L440)
