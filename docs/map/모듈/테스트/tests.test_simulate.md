---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_simulate.py"
owners:
  - "박성훈"
features:
  - "F-12"
aliases:
  - "test_simulate.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-12"
  - "owner/박성훈"
---

# tests.test_simulate

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-12 배차간격 변경 시뮬레이션]] (박성훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [tests/test_simulate.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_simulate.py) (122줄)
- 계층: [[테스트]]
- 기능: [[F-12 배차간격 변경 시뮬레이션]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fsimulate["tests.test_simulate"]:::me
    n_tests_2etest_5fsimulate --> n_app_2edomains_2ebus_2esimulator["bus.simulator"]:::code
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
- `POST /api/bus/simulate` → [[app.domains.bus.adapter]] [`simulate_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L421)

## 의존

- 이 파일이 쓰는 것: [[app.domains.bus.simulator]]

## 테스트 함수 (7개)

- `test_shorter_interval_lowers_congestion`
- `test_same_interval_as_now_changes_nothing`
- `test_congestion_scales_with_interval`
- `test_interval_outside_route_limits_is_rejected`
- `test_unknown_route_and_bad_input`
- `test_fleet_need_grows_with_shorter_interval`
- `test_fleet_need_counts_departures_in_last_run_time`

## 주요 정의

- def [`test_shorter_interval_lowers_congestion`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_simulate.py#L18)
- def [`test_same_interval_as_now_changes_nothing`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_simulate.py#L37)
- def [`test_congestion_scales_with_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_simulate.py#L53)
- def [`test_interval_outside_route_limits_is_rejected`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_simulate.py#L67)
- def [`test_unknown_route_and_bad_input`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_simulate.py#L81)
- def [`test_fleet_need_grows_with_shorter_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_simulate.py#L95)
- def [`test_fleet_need_counts_departures_in_last_run_time`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_simulate.py#L110)
- 그 밖에 내부 함수(`_`로 시작) 2개
