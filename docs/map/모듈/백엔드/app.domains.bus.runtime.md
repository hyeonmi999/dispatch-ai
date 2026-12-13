---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/runtime.py"
owners:
  - "박성훈"
features:
  - "P-7"
aliases:
  - "runtime.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/P-7"
  - "owner/박성훈"
---

# app.domains.bus.runtime

> [!info] 이 파일 한눈에
> **하는 일** — 시간대별 한 바퀴 운행시간: OA-21217 구간 운행시간으로 하루 값과 최근 8주 중앙값 표 (P-7)
> **어느 기능의 일부인가** — [[P-7 시간대별 운행시간]] (박성훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/runtime.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/runtime.py) (156줄)
- 계층: [[도메인 계층]]
- 기능: [[P-7 시간대별 운행시간]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2eruntime["bus.runtime"]:::me
    n_app_2edomains_2ebus_2edata["bus.data"]:::code --> n_app_2edomains_2ebus_2eruntime
    n_scripts_2ebuild_5fruntime_5ftable["build_runtime_table"]:::code --> n_app_2edomains_2ebus_2eruntime
    n_scripts_2efleet_5fmargin["fleet_margin"]:::code --> n_app_2edomains_2ebus_2eruntime
    n_app_2edomains_2ebus_2eruntime --> n_app_2edomains_2ebus_2efeatures["bus.features"]:::code
    tests_n["테스트 1개가 import"]:::more -.-> n_app_2edomains_2ebus_2eruntime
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.features]]
- 이 파일을 쓰는 것: [[app.domains.bus.data]] · [[scripts.build_runtime_table]] · [[scripts.fleet_margin]]

## 이 파일을 import하는 테스트

[[tests.test_runtime]]

## 쓰는 설정값

`BUS_RUNTIME_LAG_DAYS` · `BUS_RUNTIME_MAX_FILL` · `BUS_RUNTIME_MIN_DAYS` · `BUS_RUNTIME_START_MINUTE` · `BUS_RUNTIME_WEEKS` — [[설정값 보기]]

## 주요 정의

- def [`trip_minutes`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/runtime.py#L36)
- def [`daily_trips`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/runtime.py#L57)
- def [`build_table`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/runtime.py#L108)
- def [`usable_asof`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/runtime.py#L142)
- def [`profile`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/runtime.py#L151)
- 그 밖에 내부 함수(`_`로 시작) 1개
