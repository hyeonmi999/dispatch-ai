---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/drift.py"
owners:
  - "박성훈"
features:
  - "R-3"
aliases:
  - "drift.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/R-3"
  - "owner/박성훈"
---

# app.domains.bus.drift

> [!info] 이 파일 한눈에
> **하는 일** — 예측 오차 점검과 재학습 권고 판정 (주별)
> **어느 기능의 일부인가** — [[R-3 모델 점검·재학습 권고]] (박성훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/drift.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/drift.py) (195줄)
- 계층: [[도메인 계층]]
- 기능: [[R-3 모델 점검·재학습 권고]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2edrift["bus.drift"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2edrift
    n_scripts_2echeck_5fdrift["check_drift"]:::code --> n_app_2edomains_2ebus_2edrift
    n_app_2edomains_2ebus_2edrift --> n_app_2edomains_2ebus_2ecalibration["bus.calibration"]:::code
    tests_n["테스트 2개가 import"]:::more -.-> n_app_2edomains_2ebus_2edrift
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.calibration]]
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[scripts.check_drift]]

## 이 파일을 import하는 테스트

[[tests.test_chat_drift]] · [[tests.test_drift]]

## 쓰는 설정값

`DRIFT_MAE_RATIO` · `DRIFT_MIN_DAYS` · `DRIFT_P90_COVERAGE_MIN` · `DRIFT_RESULTS_DIR` · `DRIFT_RETRAIN_STEPS` — [[설정값 보기]]

## 주요 정의

- def [`check_id`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/drift.py#L40)
- def [`judge`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/drift.py#L75)
- def [`weeks`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/drift.py#L149)
- def [`save_check`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/drift.py#L162)
- def [`load_check`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/drift.py#L170)
- def [`list_checks`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/drift.py#L180)
- 그 밖에 내부 함수(`_`로 시작) 2개

## 이 파일이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#모델 점검·재학습 권고|모델 점검·재학습 권고]]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#예측이 낡으면 알림|예측이 낡으면 알림]]
