---
generated: dispatch-ai-vault
kind: "모듈"
layer: "화면 계층"
source: "frontend/src/trafficBands.js"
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

# trafficBands.js

> [!info] 이 파일 한눈에
> **하는 일** — 노선 지도 "도로 교통 띠" 조각 계산 (Leaflet 없이 계산만 → tests/trafficBands.test.mjs)
> **어느 기능의 일부인가** — [[P-9 실시간 사고·정체 알림]] (박성훈)
> **어디에 있나** — [[화면 계층]]: Vue 3 + Vite 패널 대시보드. API 호출은 api.js 한 곳에서만 함
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [frontend/src/trafficBands.js](https://github.com/hyeonmi999/dispatch-ai/blob/dev/frontend/src/trafficBands.js) (132줄)
- 계층: [[화면 계층]]
- 기능: [[P-9 실시간 사고·정체 알림]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_trafficBands_2ejs["trafficBands.js"]:::me
    n_MapView_2evue["MapView.vue"]:::fe --> n_trafficBands_2ejs
    tests_n["테스트 1개가 import"]:::more -.-> n_trafficBands_2ejs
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

- 이 파일을 쓰는 것: [[MapView.vue]]

## 이 파일을 import하는 테스트

[[trafficBands.test.mjs]]
