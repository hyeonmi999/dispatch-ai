---
generated: dispatch-ai-vault
kind: "모듈"
layer: "화면 계층"
source: "frontend/src/components/Dashboard.vue"
owners:
  - "박성훈"
  - "오정훈"
  - "김주혜"
features:
  - "F-06"
  - "P-6"
tags:
  - "dispatch-ai/모듈"
  - "layer/화면"
  - "feature/F-06"
  - "feature/P-6"
  - "owner/박성훈"
  - "owner/오정훈"
---

# Dashboard.vue

> [!info] 이 파일 한눈에
> **하는 일** — 메인 화면: 상단 막대·도구줄(날짜·시간·프리셋)·패널 15개·내 화면 탭
> **어느 기능의 일부인가** — [[F-06 대시보드 화면]] (초기 구현(공통)) · [[P-6 내 화면 탭·디자인]] (박성훈)
> **어디에 있나** — [[화면 계층]]: Vue 3 + Vite 패널 대시보드. API 호출은 api.js 한 곳에서만 함
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[박성훈]] · 커밋으로 고친 사람 [[박성훈]], [[오정훈]], [[김주혜]]

- 원문: [frontend/src/components/Dashboard.vue](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/frontend/src/components/Dashboard.vue) (734줄)
- 계층: [[화면 계층]]
- 기능: [[F-06 대시보드 화면]] · [[P-6 내 화면 탭·디자인]]
- 고친 사람 (커밋 많은 순): [[박성훈]], [[오정훈]], [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_Dashboard_2evue["Dashboard.vue"]:::me
    n_App_2evue["App.vue"]:::fe --> n_Dashboard_2evue
    n_Dashboard_2evue --> n_AdvicePanel_2evue["AdvicePanel.vue"]:::fe
    n_Dashboard_2evue --> n_AppLogo_2evue["AppLogo.vue"]:::fe
    n_Dashboard_2evue --> n_AskPanel_2evue["AskPanel.vue"]:::fe
    n_Dashboard_2evue --> n_BacktestPanel_2evue["BacktestPanel.vue"]:::fe
    n_Dashboard_2evue --> n_ChatPanel_2evue["ChatPanel.vue"]:::fe
    n_Dashboard_2evue --> n_ComingSoon_2evue["ComingSoon.vue"]:::fe
    n_Dashboard_2evue --> n_DocumentAdminPanel_2evue["DocumentAdminPanel.vue"]:::fe
    n_Dashboard_2evue --> n_DriftPanel_2evue["DriftPanel.vue"]:::fe
    n_Dashboard_2evue --> n_ForecastChart_2evue["ForecastChart.vue"]:::fe
    n_Dashboard_2evue --> n_HistoryPanel_2evue["HistoryPanel.vue"]:::fe
    n_Dashboard_2evue --> more_d["… 외 8개"]:::more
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

- `GET /api/bus/meta` → [[app.domains.bus.adapter]] [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L336)
- `GET /api/bus/overview` → [[app.domains.bus.adapter]] [`overview`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L476)
- `GET /api/bus/routes/{route}/geometry` → [[app.domains.bus.adapter]] [`geometry`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L348)
- `GET /api/bus/routes/{route}/stops` → [[app.domains.bus.adapter]] [`stops`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L378)
- `GET /api/bus/routes/{route}/timeseries` → [[app.domains.bus.adapter]] [`timeseries`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L356)
- `GET /api/domains` → [[app.api.routes]] [`domains`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L62)
- `GET /api/health` → [[app.api.routes]] [`health`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L52)

## 의존

- 이 파일이 쓰는 것: [[AdvicePanel.vue]] · [[AppLogo.vue]] · [[AskPanel.vue]] · [[BacktestPanel.vue]] · [[ChatPanel.vue]] · [[ComingSoon.vue]] · [[DocumentAdminPanel.vue]] · [[DriftPanel.vue]] · [[ForecastChart.vue]] · [[HistoryPanel.vue]] · [[MapView.vue]] · [[MetricsCard.vue]] · [[OptimizePanel.vue]] · [[PanelGrid.vue]] · [[StatusPanel.vue]] · [[StopChart.vue]] · [[WhatIfPanel.vue]] · [[api.js]] · [[layout.js]] · [[theme.js]]
- 이 파일을 쓰는 것: [[App.vue]]
