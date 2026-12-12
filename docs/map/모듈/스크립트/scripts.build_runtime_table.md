---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/build_runtime_table.py"
owners:
  - "박성훈"
features:
  - "P-7"
aliases:
  - "build_runtime_table.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/P-7"
  - "owner/박성훈"
---

# scripts.build_runtime_table

> [!info] 이 파일 한눈에
> **하는 일** — 시간대별 한 바퀴 운행시간 표  (이슈 #42 방법 1, docs/plans/park-next.md Task P-7)
> **어느 기능의 일부인가** — [[P-7 시간대별 운행시간]] (박성훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [scripts/build_runtime_table.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/build_runtime_table.py) (74줄)
- 계층: [[배치·도구]]
- 기능: [[P-7 시간대별 운행시간]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2ebuild_5fruntime_5ftable["build_runtime_table"]:::me
    n_scripts_2ebuild_5fruntime_5ftable --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_scripts_2ebuild_5fruntime_5ftable --> n_app_2edomains_2ebus_2eruntime["bus.runtime"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.data]] · [[app.domains.bus.runtime]]

## 쓰는 설정값

`BUS_RUNTIME_TABLE` · `BUS_RUNTIME_TRIPS` · `BUS_RUNTIME_WEEKS` · `INTERIM_DIR` — [[설정값 보기]]

## 주요 정의

- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/build_runtime_table.py#L34)
