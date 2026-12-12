---
generated: dispatch-ai-vault
kind: "모듈"
layer: "화면 계층"
source: "frontend/src/components/TrafficPanel.vue"
owners:
  - "박성훈"
features:
  - "P-9"
tags:
  - "dispatch-ai/모듈"
  - "layer/화면"
  - "feature/P-9"
  - "owner/박성훈"
---

# TrafficPanel.vue

> [!info] 이 파일 한눈에
> **하는 일** — 실시간 돌발·정체 (이슈 #42 방법 2): 노선 경로 위 사고·공사와 평소보다 늘어난 한 바퀴 시간을 알림. 배차는 바꾸지 않음
> **어느 기능의 일부인가** — [[P-9 실시간 사고·정체 알림]] (박성훈)
> **어디에 있나** — [[화면 계층]]: Vue 3 + Vite 패널 대시보드. API 호출은 api.js 한 곳에서만 함
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [frontend/src/components/TrafficPanel.vue](https://github.com/hyeonmi999/dispatch-ai/blob/dev/frontend/src/components/TrafficPanel.vue) (328줄)
- 계층: [[화면 계층]]
- 기능: [[P-9 실시간 사고·정체 알림]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_TrafficPanel_2evue["TrafficPanel.vue"]:::me
    n_Dashboard_2evue["Dashboard.vue"]:::fe --> n_TrafficPanel_2evue
    n_TrafficPanel_2evue --> n_IncidentIcon_2evue["IncidentIcon.vue"]:::fe
    n_TrafficPanel_2evue --> n_traffic_2ejs["traffic.js"]:::fe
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

- `GET /api/bus/traffic/alerts` → [[app.domains.bus.adapter]] [`traffic_alerts`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L645)
- `GET /api/bus/traffic/snapshots` → [[app.domains.bus.adapter]] [`traffic_snapshots`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L652)

## 의존

- 이 파일이 쓰는 것: [[IncidentIcon.vue]] · [[api.js]] · [[traffic.js]]
- 이 파일을 쓰는 것: [[Dashboard.vue]]
