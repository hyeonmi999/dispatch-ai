---
generated: dispatch-ai-vault
kind: "모듈"
layer: "저장 계층"
source: "app/db/repository.py"
owners:
  - "박성훈"
  - "오정훈"
features:
  - "F-07"
  - "F-24"
aliases:
  - "repository.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/저장"
  - "feature/F-07"
  - "feature/F-24"
  - "owner/박성훈"
  - "owner/오정훈"
---

# app.db.repository

> [!info] 이 파일 한눈에
> **하는 일** — 이력 저장·조회 함수 (값은 바인딩으로만, 현재 위치는 저장하지 않음)
> **어느 기능의 일부인가** — [[F-07 권고 검토·이력]] (초기 구현(공통)) · [[F-24 최적화·챗봇 이력 DB]] (오정훈)
> **어디에 있나** — [[저장 계층]]: SQLAlchemy async + MariaDB. 모델은 database.py 한 곳, 저장·조회는 repository.py
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[오정훈]] · 커밋으로 고친 사람 [[박성훈]], [[오정훈]]

- 원문: [app/db/repository.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py) (339줄)
- 계층: [[저장 계층]]
- 기능: [[F-07 권고 검토·이력]] · [[F-24 최적화·챗봇 이력 DB]]
- 고친 사람 (커밋 많은 순): [[박성훈]], [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edb_2erepository["db.repository"]:::me
    n_app_2eapi_2eroutes["api.routes"]:::api --> n_app_2edb_2erepository
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edb_2erepository
    n_scripts_2eexport_5fchat_5ffeedback["export_chat_feedback"]:::code --> n_app_2edb_2erepository
    n_app_2edb_2erepository --> n_app_2edb_2edatabase["db.database"]:::db
    tests_n["테스트 4개가 import"]:::more -.-> n_app_2edb_2erepository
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.db.database]]
- 이 파일을 쓰는 것: [[app.api.routes]] · [[app.domains.bus.adapter]] · [[scripts.export_chat_feedback]]

## 이 파일을 import하는 테스트

[[tests.test_chat_feedback]] · [[tests.test_drift]] · [[tests.test_optimize]] · [[tests.test_review_fixes]]

## 쓰는 설정값

`LIST_LIMIT_MAX` — [[설정값 보기]]

## 테이블

[[DB prediction_log|prediction_log]] · [[DB advisory_log|advisory_log]] · [[DB advisory_batch|advisory_batch]] · [[DB qa_log|qa_log]] · [[DB chat_log|chat_log]] · [[DB optimization_run|optimization_run]] · [[DB retrain_review|retrain_review]] · [[DB chat_feedback|chat_feedback]]

## 주요 정의

- def [`save_prediction`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L28)
- def [`save_advisory`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L44)
- def [`save_batch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L67)
- def [`list_batches`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L84)
- def [`get_batch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L101)
- def [`save_qa`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L125)
- def [`without_location`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L141)
- def [`save_chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L151)
- def [`save_chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L168)
- def [`list_chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L186)
- def [`same_optimization_run`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L203)
- def [`save_optimization_run`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L214)
- def [`list_optimization_runs`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L244)
- def [`list_advisories`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L258)
- def [`get_advisory`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L276)
- def [`review_advisory`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L293)
- def [`get_retrain_reviews`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L315)
- def [`save_retrain_review`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L325)
- 그 밖에 내부 함수(`_`로 시작) 3개

## 이 파일이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#배차 권고|배차 권고]]
- 요청 흐름: [[요청 흐름 보기#배차 상담 챗봇|배차 상담 챗봇]]
- 요청 흐름: [[요청 흐름 보기#규정 질의응답|규정 질의응답]]
- 요청 흐름: [[요청 흐름 보기#전 노선 배차 최적화|전 노선 배차 최적화]]
- 요청 흐름: [[요청 흐름 보기#모델 점검·재학습 권고|모델 점검·재학습 권고]]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#모든 권고는 사람이 결정|모든 권고는 사람이 결정]]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#개인 위치는 남기지 않음|개인 위치는 남기지 않음]]
