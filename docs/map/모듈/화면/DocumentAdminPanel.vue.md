---
generated: dispatch-ai-vault
kind: "모듈"
layer: "화면 계층"
source: "frontend/src/components/DocumentAdminPanel.vue"
owners:
  - "김주혜"
features:
  - "F-36"
tags:
  - "dispatch-ai/모듈"
  - "layer/화면"
  - "feature/F-36"
  - "owner/김주혜"
---

# DocumentAdminPanel.vue

> [!info] 이 파일 한눈에
> **하는 일** — 법규 문서 관리 (추가·수정·삭제, 등급)
> **어느 기능의 일부인가** — [[F-36 법규 문서 관리 백오피스]] (김주혜)
> **어디에 있나** — [[화면 계층]]: Vue 3 + Vite 패널 대시보드. API 호출은 api.js 한 곳에서만 함
> **누가 만들었나** — 기능 담당 [[김주혜]] · 커밋으로 고친 사람 [[김주혜]]

- 원문: [frontend/src/components/DocumentAdminPanel.vue](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/frontend/src/components/DocumentAdminPanel.vue) (203줄)
- 계층: [[화면 계층]]
- 기능: [[F-36 법규 문서 관리 백오피스]]
- 고친 사람 (커밋 많은 순): [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_DocumentAdminPanel_2evue["DocumentAdminPanel.vue"]:::me
    n_Dashboard_2evue["Dashboard.vue"]:::fe --> n_DocumentAdminPanel_2evue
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

- `DELETE /api/bus/documents/{file}` → [[app.domains.bus.adapter]] [`delete_document`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L331)
- `GET /api/bus/documents` → [[app.domains.bus.adapter]] [`list_documents`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L311)
- `POST /api/bus/documents` → [[app.domains.bus.adapter]] [`create_document`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L316)
- `PUT /api/bus/documents/{file}` → [[app.domains.bus.adapter]] [`update_document`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L326)

## 의존

- 이 파일이 쓰는 것: [[api.js]]
- 이 파일을 쓰는 것: [[Dashboard.vue]]
