---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/eval_guide_baseline.py"
owners:
  - "오정훈"
features:
  - "F-28"
aliases:
  - "eval_guide_baseline.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-28"
  - "owner/오정훈"
---

# scripts.eval_guide_baseline

> [!info] 이 파일 한눈에
> **하는 일** — 길안내 기준선 비교 (계획서 oh-evaluation.md Task E-13)
> **어느 기능의 일부인가** — [[F-28 버스 길안내 (챗봇)]] (오정훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [scripts/eval_guide_baseline.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_guide_baseline.py) (155줄)
- 계층: [[배치·도구]]
- 기능: [[F-28 버스 길안내 (챗봇)]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2eeval_5fguide_5fbaseline["eval_guide_baseline"]:::me
    n_scripts_2eeval_5fguide_5fbaseline --> n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code
    n_scripts_2eeval_5fguide_5fbaseline --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_scripts_2eeval_5fguide_5fbaseline --> n_app_2edomains_2ebus_2eguide["bus.guide"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.adapter]] · [[app.domains.bus.advisor]] · [[app.domains.bus.guide]]

## 쓰는 설정값

`CONGESTION_HIGH` · `CONGESTION_LEVELS` · `GUIDE_CROWD_MIN_GAP` · `GUIDE_CROWD_TRADEOFF_MIN` — [[설정값 보기]]

## 주요 정의

- def [`shared_pairs`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_guide_baseline.py#L42)
- def [`actual_congestion`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_guide_baseline.py#L58)
- def [`mean`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_guide_baseline.py#L73)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_guide_baseline.py#L77)
