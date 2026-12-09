---
generated: dispatch-ai-vault
kind: "모듈"
layer: "화면 계층"
source: "frontend/src/api.js"
owners:
  - "박성훈"
  - "김주혜"
  - "오정훈"
features:
  - "F-06"
tags:
  - "dispatch-ai/모듈"
  - "layer/화면"
  - "feature/F-06"
  - "owner/박성훈"
  - "owner/김주혜"
---

# api.js

> [!info] 이 파일 한눈에
> **하는 일** — 백엔드 API 호출 한 곳 (axios, /api 프록시), 오류 문장·혼잡도 색·표시 형식
> **어느 기능의 일부인가** — [[F-06 대시보드 화면]] (초기 구현(공통))
> **어디에 있나** — [[화면 계층]]: Vue 3 + Vite 패널 대시보드. API 호출은 api.js 한 곳에서만 함
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]], [[김주혜]], [[오정훈]]

- 원문: [frontend/src/api.js](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/frontend/src/api.js) (62줄)
- 계층: [[화면 계층]]
- 기능: [[F-06 대시보드 화면]]
- 고친 사람 (커밋 많은 순): [[박성훈]], [[김주혜]], [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_api_2ejs["api.js"]:::me
    n_AdviceCard_2evue["AdviceCard.vue"]:::fe --> n_api_2ejs
    n_AdvicePanel_2evue["AdvicePanel.vue"]:::fe --> n_api_2ejs
    n_AskPanel_2evue["AskPanel.vue"]:::fe --> n_api_2ejs
    n_BacktestPanel_2evue["BacktestPanel.vue"]:::fe --> n_api_2ejs
    n_BatchAdvice_2evue["BatchAdvice.vue"]:::fe --> n_api_2ejs
    n_ChatPanel_2evue["ChatPanel.vue"]:::fe --> n_api_2ejs
    n_ComingSoon_2evue["ComingSoon.vue"]:::fe --> n_api_2ejs
    n_Dashboard_2evue["Dashboard.vue"]:::fe --> n_api_2ejs
    n_DocumentAdminPanel_2evue["DocumentAdminPanel.vue"]:::fe --> n_api_2ejs
    n_DriftPanel_2evue["DriftPanel.vue"]:::fe --> n_api_2ejs
    more_u["… 외 7개"]:::more --> n_api_2ejs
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

- 이 파일이 쓰는 것: [[theme.js]]
- 이 파일을 쓰는 것: [[AdviceCard.vue]] · [[AdvicePanel.vue]] · [[AskPanel.vue]] · [[BacktestPanel.vue]] · [[BatchAdvice.vue]] · [[ChatPanel.vue]] · [[ComingSoon.vue]] · [[Dashboard.vue]] · [[DocumentAdminPanel.vue]] · [[DriftPanel.vue]] · [[GuideModal.vue]] · [[HistoryPanel.vue]] · [[MapView.vue]] · [[OptimizePanel.vue]] · [[StatusPanel.vue]] · [[StopChart.vue]] · [[WhatIfPanel.vue]]
