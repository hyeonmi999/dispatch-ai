---
generated: dispatch-ai-vault
kind: "모듈"
layer: "API 계층"
source: "app/main.py"
owners:
  - "박성훈"
  - "오정훈"
features:
  - "F-00"
aliases:
  - "main.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/API"
  - "feature/F-00"
  - "owner/박성훈"
  - "owner/오정훈"
---

# app.main

> [!info] 이 파일 한눈에
> **하는 일** — FastAPI 앱 생성, 예외 처리(501·400 → {status, detail}), 도메인 레지스트리와 라우터 등록
> **어느 기능의 일부인가** — [[F-00 공통 플랫폼·도메인 확장]] (초기 구현(공통))
> **어디에 있나** — [[API 계층]]: FastAPI 라우터. 로직 없이 어댑터를 부르고 이력을 저장 (공통 /api/{domain}/... + 버스 전용 /api/bus/...)
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]], [[오정훈]]

- 원문: [app/main.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/main.py) (118줄)
- 계층: [[API 계층]]
- 기능: [[F-00 공통 플랫폼·도메인 확장]]
- 고친 사람 (커밋 많은 순): [[박성훈]], [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2emain["main"]:::me
    n_scripts_2ecompare_5fguide_5ftime_5fbasis["compare_guide_time_basis"]:::code --> n_app_2emain
    n_scripts_2eeval_5fchat_5fnote["eval_chat_note"]:::code --> n_app_2emain
    n_scripts_2eeval_5flatency["eval_latency"]:::code --> n_app_2emain
    n_app_2emain --> n_app_2eapi_2eroutes["api.routes"]:::api
    n_app_2emain --> n_app_2ecore_2edomain["core.domain"]:::code
    n_app_2emain --> n_app_2ecore_2ellm["core.llm"]:::code
    n_app_2emain --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_app_2emain --> n_app_2edb_2edatabase["db.database"]:::db
    n_app_2emain --> n_app_2edomains["domains"]:::code
    tests_n["테스트 1개가 import"]:::more -.-> n_app_2emain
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

## 부르는 API

- `GET /api/{domain}/schema` → [[app.api.routes]] [`schema`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L67)

## 의존

- 이 파일이 쓰는 것: [[app.api.routes]] · [[app.core.domain]] · [[app.core.llm]] · [[app.core.registry]] · [[app.db.database]] · [[app.domains]]
- 이 파일을 쓰는 것: [[scripts.compare_guide_time_basis]] · [[scripts.eval_chat_note]] · [[scripts.eval_latency]]

## 이 파일을 import하는 테스트

[[tests.conftest]]

## 주요 정의

- def [`lifespan`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/main.py#L35)
- def [`not_implemented_handler`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/main.py#L71)
- def [`invalid_request_handler`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/main.py#L82)
- def [`llm_config_handler`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/main.py#L87)
- def [`http_error_handler`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/main.py#L98)
- def [`request_validation_handler`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/main.py#L104)

## 이 파일이 나오는 곳

- AI 신뢰 장치: [[AI 신뢰 장치 보기#오류는 한 형식으로|오류는 한 형식으로]]
