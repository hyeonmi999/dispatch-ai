---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/compare_guide_time_basis.py"
owners:
  - "박성훈"
features:
  - "F-28"
aliases:
  - "compare_guide_time_basis.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-28"
  - "owner/박성훈"
---

# scripts.compare_guide_time_basis

> [!info] 이 파일 한눈에
> **하는 일** — 길안내 혼잡도의 시간 기준 비교: 승객 시계 시각 대 기점 출발 시각 (P-3)
> **어느 기능의 일부인가** — [[F-28 버스 길안내 (챗봇)]] (오정훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [scripts/compare_guide_time_basis.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/compare_guide_time_basis.py) (93줄)
- 계층: [[배치·도구]]
- 기능: [[F-28 버스 길안내 (챗봇)]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2ecompare_5fguide_5ftime_5fbasis["compare_guide_time_basis"]:::me
    n_scripts_2ecompare_5fguide_5ftime_5fbasis --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_scripts_2ecompare_5fguide_5ftime_5fbasis --> n_app_2emain["main"]:::api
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.registry]] · [[app.main]]

## 쓰는 설정값

`EVAL_RESULTS_DIR` · `GUIDE_CLOCK_MINUTE` — [[설정값 보기]]

## 주요 정의

- def [`compare`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/compare_guide_time_basis.py#L36)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/compare_guide_time_basis.py#L63)
