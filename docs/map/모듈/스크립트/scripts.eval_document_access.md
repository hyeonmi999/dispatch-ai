---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/eval_document_access.py"
owners:
  - "김주혜"
aliases:
  - "eval_document_access.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "owner/김주혜"
---

# scripts.eval_document_access

> [!info] 이 파일 한눈에
> **하는 일** — M3.3 등급별 출처 제외 검증. 합성 문서·고정 임베딩 사용, 실제 법규 정확도 평가 아님.
> **어느 기능의 일부인가** — 기능 목록에 직접 걸린 기능 없음 (여러 기능이 함께 쓰는 공용 파일)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 커밋으로 고친 사람 [[김주혜]]

- 원문: [scripts/eval_document_access.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_document_access.py) (121줄)
- 계층: [[배치·도구]]
- 기능: —
- 고친 사람 (커밋 많은 순): [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2eeval_5fdocument_5faccess["eval_document_access"]:::me
    n_scripts_2eeval_5fdocument_5faccess --> n_app_2eapi_2eroutes["api.routes"]:::api
    n_scripts_2eeval_5fdocument_5faccess --> n_app_2ecore_2edocuments["core.documents"]:::code
    n_scripts_2eeval_5fdocument_5faccess --> n_app_2ecore_2erag["core.rag"]:::code
    n_scripts_2eeval_5fdocument_5faccess --> n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code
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

- `POST /api/{domain}/ask` → [[app.api.routes]] [`ask`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L110)

## 의존

- 이 파일이 쓰는 것: [[app.api.routes]] · [[app.config]] · [[app.core.documents]] · [[app.core.rag]] · [[app.domains.bus.adapter]]

## 쓰는 설정값

`ROLE_GRADES` — [[설정값 보기]]

## 주요 정의

- def [`evaluate`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_document_access.py#L15)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_document_access.py#L102)
