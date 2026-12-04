---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/experiment_short_lag.py"
owners:
  - "오정훈"
  - "박성훈"
features:
  - "F-02"
aliases:
  - "experiment_short_lag.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-02"
  - "owner/오정훈"
  - "owner/박성훈"
---

# scripts.experiment_short_lag

> [!info] 이 파일 한눈에
> **하는 일** — 단기 모델 실험: 3주 전(현재) vs 2주 전 입력 (서비스 코드·모델은 건드리지 않음)
> **어느 기능의 일부인가** — [[F-02 승객 수 예측]] (초기 구현(공통))
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[오정훈]], [[박성훈]]

- 원문: [scripts/experiment_short_lag.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/experiment_short_lag.py) (195줄)
- 계층: [[배치·도구]]
- 기능: [[F-02 승객 수 예측]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2eexperiment_5fshort_5flag["experiment_short_lag"]:::me
    n_scripts_2eexperiment_5fshort_5flag --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_scripts_2eexperiment_5fshort_5flag --> n_app_2edomains_2ebus_2efeatures["bus.features"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.data]] · [[app.domains.bus.features]]

## 쓰는 설정값

`BUS_VALID_START` — [[설정값 보기]]

## 주요 정의

- def [`mae`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/experiment_short_lag.py#L55)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/experiment_short_lag.py#L61)
