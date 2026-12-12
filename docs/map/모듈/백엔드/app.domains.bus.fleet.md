---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/fleet.py"
owners:
  - "박성훈"
features:
  - "F-04"
  - "F-12"
  - "F-13"
aliases:
  - "fleet.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-04"
  - "feature/F-12"
  - "feature/F-13"
  - "owner/박성훈"
---

# app.domains.bus.fleet

> [!info] 이 파일 한눈에
> **하는 일** — 도로 위 버스 대수 계산 (권고·시뮬레이션·최적화 공용)
> **어느 기능의 일부인가** — [[F-04 규칙 기반 배차 권고]] (초기 구현(공통)) · [[F-12 배차간격 변경 시뮬레이션]] (박성훈) · [[F-13 전 노선 배차 최적화 알고리즘]] (박성훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/fleet.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/fleet.py) (58줄)
- 계층: [[도메인 계층]]
- 기능: [[F-04 규칙 기반 배차 권고]] · [[F-12 배차간격 변경 시뮬레이션]] · [[F-13 전 노선 배차 최적화 알고리즘]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2efleet["bus.fleet"]:::me
    n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code --> n_app_2edomains_2ebus_2efleet
    n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::code --> n_app_2edomains_2ebus_2efleet
    n_app_2edomains_2ebus_2esimulator["bus.simulator"]:::code --> n_app_2edomains_2ebus_2efleet
    n_app_2edomains_2ebus_2etraffic["bus.traffic"]:::code --> n_app_2edomains_2ebus_2efleet
    n_scripts_2ecompare_5fruntime["compare_runtime"]:::code --> n_app_2edomains_2ebus_2efleet
    n_scripts_2efleet_5fmargin["fleet_margin"]:::code --> n_app_2edomains_2ebus_2efleet
    tests_n["테스트 2개가 import"]:::more -.-> n_app_2edomains_2ebus_2efleet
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

- 이 파일을 쓰는 것: [[app.domains.bus.advisor]] · [[app.domains.bus.optimizer]] · [[app.domains.bus.simulator]] · [[app.domains.bus.traffic]] · [[scripts.compare_runtime]] · [[scripts.fleet_margin]]

## 이 파일을 import하는 테스트

[[tests.test_forecast]] · [[tests.test_runtime]]

## 주요 정의

- def [`run_at`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/fleet.py#L21)
- def [`minutes_on_road`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/fleet.py#L26)
- def [`checkpoints`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/fleet.py#L35)
- def [`on_road`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/fleet.py#L48)
- def [`peak_on_road`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/fleet.py#L53)
