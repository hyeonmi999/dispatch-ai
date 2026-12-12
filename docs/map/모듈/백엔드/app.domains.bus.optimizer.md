---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/optimizer.py"
owners:
  - "박성훈"
features:
  - "F-13"
aliases:
  - "optimizer.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-13"
  - "owner/박성훈"
---

# app.domains.bus.optimizer

> [!info] 이 파일 한눈에
> **하는 일** — 전 노선 배차 최적화 (OR-Tools CP-SAT, 비교용 그리디)
> **어느 기능의 일부인가** — [[F-13 전 노선 배차 최적화 알고리즘]] (박성훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/optimizer.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/optimizer.py) (358줄)
- 계층: [[도메인 계층]]
- 기능: [[F-13 전 노선 배차 최적화 알고리즘]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2eoptimizer
    n_app_2edomains_2ebus_2ebacktest["bus.backtest"]:::code --> n_app_2edomains_2ebus_2eoptimizer
    n_scripts_2ebacktest["backtest"]:::code --> n_app_2edomains_2ebus_2eoptimizer
    n_scripts_2ecompare_5fruntime["compare_runtime"]:::code --> n_app_2edomains_2ebus_2eoptimizer
    n_scripts_2efleet_5fmargin["fleet_margin"]:::code --> n_app_2edomains_2ebus_2eoptimizer
    n_app_2edomains_2ebus_2eoptimizer --> n_app_2ecore_2edomain["core.domain"]:::code
    n_app_2edomains_2ebus_2eoptimizer --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_app_2edomains_2ebus_2eoptimizer --> n_app_2edomains_2ebus_2ecalibration["bus.calibration"]:::code
    n_app_2edomains_2ebus_2eoptimizer --> n_app_2edomains_2ebus_2efleet["bus.fleet"]:::code
    tests_n["테스트 4개가 import"]:::more -.-> n_app_2edomains_2ebus_2eoptimizer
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.domain]] · [[app.domains.bus.advisor]] · [[app.domains.bus.calibration]] · [[app.domains.bus.fleet]]
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[app.domains.bus.backtest]] · [[scripts.backtest]] · [[scripts.compare_runtime]] · [[scripts.fleet_margin]]

## 이 파일을 import하는 테스트

[[tests.test_audit_fixes]] · [[tests.test_backtest]] · [[tests.test_optimize]] · [[tests.test_runtime]]

## 쓰는 설정값

`BUS_CAPACITY` · `BUS_OPT_FLEET_MARGIN` · `BUS_OPT_SEED` · `BUS_OPT_TIME_LIMIT_SEC` · `BUS_OPT_WEIGHTS` · `BUS_RUNTIME_WEEKS` · `CONGESTION_CUT_MAX` · `CONGESTION_HIGH` · `CONGESTION_TARGET` — [[설정값 보기]]

## 주요 정의

- def [`runtime_used`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/optimizer.py#L71)
- def [`service_minutes`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/optimizer.py#L87)
- def [`trip_bounds`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/optimizer.py#L98)
- def [`collect_inputs`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/optimizer.py#L109)
- def [`solve_cpsat`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/optimizer.py#L182)
- def [`solve_greedy`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/optimizer.py#L245)
- def [`build_result`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/optimizer.py#L276)
- def [`optimize`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/optimizer.py#L345)
- 그 밖에 내부 함수(`_`로 시작) 5개

## 이 파일이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#전 노선 배차 최적화|전 노선 배차 최적화]]
