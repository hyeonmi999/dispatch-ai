---
generated: dispatch-ai-vault
kind: "모듈"
layer: "화면 계층"
source: "frontend/src/components/ChatPanel.vue"
owners:
  - "오정훈"
  - "김주혜"
features:
  - "F-25"
  - "F-27"
tags:
  - "dispatch-ai/모듈"
  - "layer/화면"
  - "feature/F-25"
  - "feature/F-27"
  - "owner/오정훈"
  - "owner/김주혜"
---

# ChatPanel.vue

> [!info] 이 파일 한눈에
> **하는 일** — 배차 상담 챗봇 대화 패널 (부른 기능·출처·숫자 검증·평가 버튼)
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈) · [[F-27 챗봇 대화 화면]] (오정훈)
> **어디에 있나** — [[화면 계층]]: Vue 3 + Vite 패널 대시보드. API 호출은 api.js 한 곳에서만 함
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]], [[김주혜]]

- 원문: [frontend/src/components/ChatPanel.vue](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/frontend/src/components/ChatPanel.vue) (275줄)
- 계층: [[화면 계층]]
- 기능: [[F-25 배차 상담 챗봇]] · [[F-27 챗봇 대화 화면]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_ChatPanel_2evue["ChatPanel.vue"]:::me
    n_Dashboard_2evue["Dashboard.vue"]:::fe --> n_ChatPanel_2evue
    n_ChatPanel_2evue --> n_BasisList_2evue["BasisList.vue"]:::fe
    n_ChatPanel_2evue --> n_BusIcon_2evue["BusIcon.vue"]:::fe
    n_ChatPanel_2evue --> n_GuideModal_2evue["GuideModal.vue"]:::fe
    n_ChatPanel_2evue --> n_SourceList_2evue["SourceList.vue"]:::fe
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

- `GET /api/{domain}/knowledge-status` → [[app.api.routes]] [`knowledge_status`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L93)
- `POST /api/{domain}/chat` → [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L131)
- `POST /api/{domain}/chat/{chat_id}/feedback` → [[app.api.routes]] [`chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L146)

## 의존

- 이 파일이 쓰는 것: [[BasisList.vue]] · [[BusIcon.vue]] · [[GuideModal.vue]] · [[SourceList.vue]] · [[api.js]]
- 이 파일을 쓰는 것: [[Dashboard.vue]]
