---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/backtest.py"
owners:
  - "박성훈"
features:
  - "F-14"
aliases:
  - "backtest.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-14"
  - "owner/박성훈"
---

# app.domains.bus.backtest

> [!info] 이 파일 한눈에
> **하는 일** — 배차 방식 성능 비교 채점 (현행·규칙·그리디·최적화)
> **어느 기능의 일부인가** — [[F-14 배차 방식 성능 비교]] (박성훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/backtest.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/backtest.py) (185줄)
- 계층: [[도메인 계층]]
- 기능: [[F-14 배차 방식 성능 비교]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2ebacktest["bus.backtest"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2ebacktest
    n_scripts_2ebacktest["backtest"]:::code --> n_app_2edomains_2ebus_2ebacktest
    n_scripts_2ecompare_5fruntime["compare_runtime"]:::code --> n_app_2edomains_2ebus_2ebacktest
    n_scripts_2efleet_5fmargin["fleet_margin"]:::code --> n_app_2edomains_2ebus_2ebacktest
    n_app_2edomains_2ebus_2ebacktest --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_app_2edomains_2ebus_2ebacktest --> n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::code
    tests_n["테스트 3개가 import"]:::more -.-> n_app_2edomains_2ebus_2ebacktest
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.advisor]] · [[app.domains.bus.optimizer]]
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[scripts.backtest]] · [[scripts.compare_runtime]] · [[scripts.fleet_margin]]

## 이 파일을 import하는 테스트

[[tests.test_backtest]] · [[tests.test_backtest_api]] · [[tests.test_runtime]]

## 쓰는 설정값

`BACKTEST_RESULT_PATH` · `CONGESTION_HIGH` · `EVAL_RESULTS_DIR` — [[설정값 보기]]

## 주요 정의

- def [`result_path`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/backtest.py#L38)
- def [`current_plan`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/backtest.py#L58)
- def [`rule_plan`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/backtest.py#L62)
- def [`decide`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/backtest.py#L72)
- def [`actual_peaks`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/backtest.py#L86)
- def [`score_cells`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/backtest.py#L97)
- def [`fleet_check`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/backtest.py#L111)
- def [`summarize`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/backtest.py#L133)
- def [`backtest_summary`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/backtest.py#L164)
