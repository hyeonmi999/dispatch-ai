---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_calibration.py"
owners:
  - "박성훈"
features:
  - "F-11"
aliases:
  - "test_calibration.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-11"
  - "owner/박성훈"
---

# tests.test_calibration

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-11 승객 수 상한 예측]] (박성훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [tests/test_calibration.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py) (157줄)
- 계층: [[테스트]]
- 기능: [[F-11 승객 수 상한 예측]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fcalibration["tests.test_calibration"]:::me
    n_tests_2etest_5fcalibration --> n_app_2edomains_2ebus_2ecalibration["bus.calibration"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.calibration]]

## 테스트 함수 (9개)

- `test_ratio_is_90th_percentile_per_route_hour`
- `test_small_sample_hour_falls_back_to_route_value`
- `test_unknown_route_raises`
- `test_missing_boarding_is_dropped_not_counted_as_zero`
- `test_ratios_do_not_see_evaluation_window`
- `test_script_writes_table_for_every_sample_route`
- `test_optimizer_uses_peak_table_and_falls_back_to_totals`
- `test_peak_samples_use_actual_max_over_any_segment`
- `test_default_tune_end_real_uses_config_and_sample_uses_first_half`

## 쓰는 설정값

`BUS_SAMPLE_ROUTES` · `BUS_TUNE_END` · `MODELS_DIR` — [[설정값 보기]]

## 주요 정의

- def [`test_ratio_is_90th_percentile_per_route_hour`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L24)
- def [`test_small_sample_hour_falls_back_to_route_value`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L38)
- def [`test_unknown_route_raises`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L51)
- def [`test_missing_boarding_is_dropped_not_counted_as_zero`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L57)
- def [`test_ratios_do_not_see_evaluation_window`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L72)
- def [`test_script_writes_table_for_every_sample_route`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L89)
- def [`test_optimizer_uses_peak_table_and_falls_back_to_totals`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L106)
- class [`_State`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L115)
- class [`_Advisor`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L122)
    - [hour_state](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L126) · [clear_cache](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L131)
- def [`test_peak_samples_use_actual_max_over_any_segment`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L135)
- def [`test_default_tune_end_real_uses_config_and_sample_uses_first_half`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_calibration.py#L148)
- 그 밖에 내부 함수(`_`로 시작) 1개
