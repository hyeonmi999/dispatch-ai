---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/compare_runtime.py"
owners:
  - "박성훈"
aliases:
  - "compare_runtime.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "owner/박성훈"
---

# scripts.compare_runtime

> [!info] 이 파일 한눈에
> **하는 일** — 고정 운행시간 ↔ 시간대별 운행시간 비교  (이슈 #42 방법 1, docs/plans/park-next.md Task P-7)
> **어느 기능의 일부인가** — 기능 목록에 직접 걸린 기능 없음 (여러 기능이 함께 쓰는 공용 파일)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 커밋으로 고친 사람 [[박성훈]]

- 원문: [scripts/compare_runtime.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/compare_runtime.py) (356줄)
- 계층: [[배치·도구]]
- 기능: —
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2ecompare_5fruntime["compare_runtime"]:::me
    n_scripts_2ecompare_5fruntime --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_scripts_2ecompare_5fruntime --> n_app_2edomains_2ebus_2ebacktest["bus.backtest"]:::code
    n_scripts_2ecompare_5fruntime --> n_app_2edomains_2ebus_2ecalibration["bus.calibration"]:::code
    n_scripts_2ecompare_5fruntime --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_scripts_2ecompare_5fruntime --> n_app_2edomains_2ebus_2efleet["bus.fleet"]:::code
    n_scripts_2ecompare_5fruntime --> n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code
    n_scripts_2ecompare_5fruntime --> n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.advisor]] · [[app.domains.bus.backtest]] · [[app.domains.bus.calibration]] · [[app.domains.bus.data]] · [[app.domains.bus.fleet]] · [[app.domains.bus.forecaster]] · [[app.domains.bus.optimizer]]

## 쓰는 설정값

`BUS_OPT_WEIGHTS` · `BUS_RUNTIME_LAG_DAYS` · `BUS_RUNTIME_TRIPS` · `BUS_RUNTIME_WEEKS` · `BUS_TUNE_END` · `EVAL_RESULTS_DIR` · `MODELS_DIR` — [[설정값 보기]]

## 주요 정의

- def [`with_fixed_run`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/compare_runtime.py#L49)
- def [`with_actual_run`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/compare_runtime.py#L58)
- def [`actual_coverage`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/compare_runtime.py#L72)
- def [`peak_split`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/compare_runtime.py#L95)
- def [`needed_by_hour`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/compare_runtime.py#L104)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/compare_runtime.py#L117)
