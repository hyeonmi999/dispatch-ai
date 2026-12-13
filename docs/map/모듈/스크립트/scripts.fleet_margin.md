---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/fleet_margin.py"
owners:
  - "박성훈"
features:
  - "P-7"
aliases:
  - "fleet_margin.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/P-7"
  - "owner/박성훈"
---

# scripts.fleet_margin

> [!info] 이 파일 한눈에
> **하는 일** — 인가대수 여유 실험  (docs/plans/park-next.md Task P-7 남은 문제, 2026-12-03 회의 근거)
> **어느 기능의 일부인가** — [[P-7 시간대별 운행시간]] (박성훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [scripts/fleet_margin.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/fleet_margin.py) (208줄)
- 계층: [[배치·도구]]
- 기능: [[P-7 시간대별 운행시간]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2efleet_5fmargin["fleet_margin"]:::me
    n_scripts_2efleet_5fmargin --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_scripts_2efleet_5fmargin --> n_app_2edomains_2ebus_2ebacktest["bus.backtest"]:::code
    n_scripts_2efleet_5fmargin --> n_app_2edomains_2ebus_2ecalibration["bus.calibration"]:::code
    n_scripts_2efleet_5fmargin --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_scripts_2efleet_5fmargin --> n_app_2edomains_2ebus_2efleet["bus.fleet"]:::code
    n_scripts_2efleet_5fmargin --> n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code
    n_scripts_2efleet_5fmargin --> n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::code
    n_scripts_2efleet_5fmargin --> n_app_2edomains_2ebus_2eruntime["bus.runtime"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.advisor]] · [[app.domains.bus.backtest]] · [[app.domains.bus.calibration]] · [[app.domains.bus.data]] · [[app.domains.bus.fleet]] · [[app.domains.bus.forecaster]] · [[app.domains.bus.optimizer]] · [[app.domains.bus.runtime]]

## 쓰는 설정값

`BUS_OPT_WEIGHTS` · `BUS_RUNTIME_LAG_DAYS` · `BUS_RUNTIME_TRIPS` · `BUS_TUNE_END` · `EVAL_RESULTS_DIR` · `MODELS_DIR` — [[설정값 보기]]

## 주요 정의

- def [`quantile_run`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/fleet_margin.py#L55)
- def [`variant_inputs`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/fleet_margin.py#L66)
- def [`over_summary`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/fleet_margin.py#L79)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/fleet_margin.py#L91)
- def [`run_window`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/fleet_margin.py#L132)
- def [`print_table`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/fleet_margin.py#L198)
