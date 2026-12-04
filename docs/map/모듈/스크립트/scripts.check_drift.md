---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/check_drift.py"
owners:
  - "박성훈"
features:
  - "R-3"
aliases:
  - "check_drift.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/R-3"
  - "owner/박성훈"
---

# scripts.check_drift

> [!info] 이 파일 한눈에
> **하는 일** — 예측 오차 점검: 미리 만든 예측과 새 주 실측을 주별로 견줘 재학습 권고 판정 (R-3, 재학습 전에 실행)
> **어느 기능의 일부인가** — [[R-3 모델 점검·재학습 권고]] (박성훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [scripts/check_drift.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/check_drift.py) (96줄)
- 계층: [[배치·도구]]
- 기능: [[R-3 모델 점검·재학습 권고]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2echeck_5fdrift["check_drift"]:::me
    n_scripts_2echeck_5fdrift --> n_app_2edomains_2ebus_2ecalibration["bus.calibration"]:::code
    n_scripts_2echeck_5fdrift --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_scripts_2echeck_5fdrift --> n_app_2edomains_2ebus_2edrift["bus.drift"]:::code
    n_scripts_2echeck_5fdrift --> n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.calibration]] · [[app.domains.bus.data]] · [[app.domains.bus.drift]] · [[app.domains.bus.forecaster]]

## 쓰는 설정값

`BUS_TUNE_END` · `DRIFT_RESULTS_DIR` — [[설정값 보기]]

## 주요 정의

- def [`forward_rows`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/check_drift.py#L36)
- def [`replay_rows`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/check_drift.py#L50)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/check_drift.py#L57)
