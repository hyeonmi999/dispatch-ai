---
generated: dispatch-ai-vault
kind: "모듈"
layer: "저장 계층"
source: "app/db/database.py"
owners:
  - "박성훈"
  - "오정훈"
features:
  - "F-07"
  - "F-24"
aliases:
  - "database.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/저장"
  - "feature/F-07"
  - "feature/F-24"
  - "owner/박성훈"
  - "owner/오정훈"
---

# app.db.database

> [!info] 이 파일 한눈에
> **하는 일** — SQLAlchemy async 모델(테이블)과 연결. DB가 꺼져 있어도 서버는 동작
> **어느 기능의 일부인가** — [[F-07 권고 검토·이력]] (초기 구현(공통)) · [[F-24 최적화·챗봇 이력 DB]] (오정훈)
> **어디에 있나** — [[저장 계층]]: SQLAlchemy async + MariaDB. 모델은 database.py 한 곳, 저장·조회는 repository.py
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[오정훈]] · 커밋으로 고친 사람 [[박성훈]], [[오정훈]]

- 원문: [app/db/database.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py) (190줄)
- 계층: [[저장 계층]]
- 기능: [[F-07 권고 검토·이력]] · [[F-24 최적화·챗봇 이력 DB]]
- 고친 사람 (커밋 많은 순): [[박성훈]], [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edb_2edatabase["db.database"]:::me
    n_app_2eapi_2eroutes["api.routes"]:::api --> n_app_2edb_2edatabase
    n_app_2edb_2erepository["db.repository"]:::db --> n_app_2edb_2edatabase
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edb_2edatabase
    n_app_2emain["main"]:::api --> n_app_2edb_2edatabase
    n_scripts_2eexport_5fchat_5ffeedback["export_chat_feedback"]:::code --> n_app_2edb_2edatabase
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

- 이 파일이 쓰는 것: [[app.config]]
- 이 파일을 쓰는 것: [[app.api.routes]] · [[app.db.repository]] · [[app.domains.bus.adapter]] · [[app.main]] · [[scripts.export_chat_feedback]]

## 쓰는 설정값

`ASYNC_DB_URL` — [[설정값 보기]]

## 테이블

[[DB prediction_log|prediction_log]] · [[DB advisory_log|advisory_log]] · [[DB advisory_batch|advisory_batch]] · [[DB qa_log|qa_log]] · [[DB chat_log|chat_log]] · [[DB optimization_run|optimization_run]] · [[DB retrain_review|retrain_review]] · [[DB chat_feedback|chat_feedback]]

## 주요 정의

- class [`Base`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L16)
- class [`PredictionLog`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L22)
- class [`AdvisoryLog`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L39)
- class [`AdvisoryBatch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L66)
- class [`QALog`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L80)
- class [`ChatLog`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L95)
- class [`OptimizationRun`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L114)
- class [`RetrainReview`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L136)
- class [`ChatFeedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L150)
- def [`init_db`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L172)
- def [`close_db`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L187)
