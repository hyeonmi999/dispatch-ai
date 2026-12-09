---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_backtest.py"
owners:
  - "박성훈"
features:
  - "F-11"
  - "F-13"
  - "F-14"
aliases:
  - "test_backtest.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-11"
  - "feature/F-13"
  - "feature/F-14"
  - "owner/박성훈"
---

# tests.test_backtest

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-11 승객 수 상한 예측]] (박성훈) · [[F-13 전 노선 배차 최적화 알고리즘]] (박성훈) · [[F-14 배차 방식 성능 비교]] (박성훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [tests/test_backtest.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_backtest.py) (126줄)
- 계층: [[테스트]]
- 기능: [[F-11 승객 수 상한 예측]] · [[F-13 전 노선 배차 최적화 알고리즘]] · [[F-14 배차 방식 성능 비교]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fbacktest["tests.test_backtest"]:::me
    n_tests_2etest_5fbacktest --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_tests_2etest_5fbacktest --> n_app_2edomains_2ebus_2ebacktest["bus.backtest"]:::code
    n_tests_2etest_5fbacktest --> n_app_2edomains_2ebus_2ecalibration["bus.calibration"]:::code
    n_tests_2etest_5fbacktest --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_tests_2etest_5fbacktest --> n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code
    n_tests_2etest_5fbacktest --> n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.advisor]] · [[app.domains.bus.backtest]] · [[app.domains.bus.calibration]] · [[app.domains.bus.data]] · [[app.domains.bus.forecaster]] · [[app.domains.bus.optimizer]]

## 테스트 함수 (7개)

- `test_more_trips_lower_actual_congestion_in_proportion`
- `test_cells_without_actual_are_not_scored`
- `test_fleet_check_flags_only_plans_that_go_over`
- `test_current_already_over_is_not_counted_as_new`
- `test_summary_metrics`
- `test_decisions_do_not_use_actual_passengers`
- `test_script_scores_all_methods_on_sample`

## 쓰는 설정값

`BUS_OPT_WEIGHTS` · `CONGESTION_HIGH` · `MODELS_DIR` · `PROCESSED_DIR` — [[설정값 보기]]

## 주요 정의

- def [`test_more_trips_lower_actual_congestion_in_proportion`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_backtest.py#L23)
- def [`test_cells_without_actual_are_not_scored`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_backtest.py#L35)
- def [`test_fleet_check_flags_only_plans_that_go_over`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_backtest.py#L41)
- def [`test_current_already_over_is_not_counted_as_new`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_backtest.py#L55)
- def [`test_summary_metrics`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_backtest.py#L66)
- def [`test_decisions_do_not_use_actual_passengers`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_backtest.py#L83)
- def [`test_script_scores_all_methods_on_sample`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_backtest.py#L116)
- 그 밖에 내부 함수(`_`로 시작) 1개
