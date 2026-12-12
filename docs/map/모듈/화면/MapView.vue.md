---
generated: dispatch-ai-vault
kind: "모듈"
layer: "화면 계층"
source: "frontend/src/components/MapView.vue"
owners:
  - "박성훈"
  - "오정훈"
features:
  - "F-03"
  - "F-06"
  - "P-10"
  - "P-9"
tags:
  - "dispatch-ai/모듈"
  - "layer/화면"
  - "feature/F-03"
  - "feature/F-06"
  - "feature/P-10"
  - "feature/P-9"
  - "owner/박성훈"
  - "owner/오정훈"
---

# MapView.vue

> [!info] 이 파일 한눈에
> **하는 일** — 서울 지도 노선도: 구간별 혼잡도 색, 혼잡 지점 깜빡임 (Leaflet)
> **어느 기능의 일부인가** — [[F-03 구간별 혼잡도 계산]] (초기 구현(공통)) · [[F-06 대시보드 화면]] (초기 구현(공통)) · [[P-10 노선 지도 나란한 줄]] (박성훈) · [[P-9 실시간 사고·정체 알림]] (박성훈)
> **어디에 있나** — [[화면 계층]]: Vue 3 + Vite 패널 대시보드. API 호출은 api.js 한 곳에서만 함
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[박성훈]] · 커밋으로 고친 사람 [[박성훈]], [[오정훈]]

- 원문: [frontend/src/components/MapView.vue](https://github.com/hyeonmi999/dispatch-ai/blob/dev/frontend/src/components/MapView.vue) (874줄)
- 계층: [[화면 계층]]
- 기능: [[F-03 구간별 혼잡도 계산]] · [[F-06 대시보드 화면]] · [[P-10 노선 지도 나란한 줄]] · [[P-9 실시간 사고·정체 알림]]
- 고친 사람 (커밋 많은 순): [[박성훈]], [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_MapView_2evue["MapView.vue"]:::me
    n_Dashboard_2evue["Dashboard.vue"]:::fe --> n_MapView_2evue
    n_GuideModal_2evue["GuideModal.vue"]:::fe --> n_MapView_2evue
    n_MapView_2evue --> n_IncidentIcon_2evue["IncidentIcon.vue"]:::fe
    n_MapView_2evue --> n_busIcon_2ejs["busIcon.js"]:::fe
    n_MapView_2evue --> n_routeLanes_2ejs["routeLanes.js"]:::fe
    n_MapView_2evue --> n_routeShape_2ejs["routeShape.js"]:::fe
    n_MapView_2evue --> n_traffic_2ejs["traffic.js"]:::fe
    n_MapView_2evue --> n_trafficBands_2ejs["trafficBands.js"]:::fe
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

- 이 파일이 쓰는 것: [[IncidentIcon.vue]] · [[api.js]] · [[busIcon.js]] · [[routeLanes.js]] · [[routeShape.js]] · [[theme.js]] · [[traffic.js]] · [[trafficBands.js]]
- 이 파일을 쓰는 것: [[Dashboard.vue]] · [[GuideModal.vue]]
