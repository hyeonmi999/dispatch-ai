---
generated: dispatch-ai-vault
kind: "모듈"
layer: "화면 계층"
source: "frontend/src/components/PanelGrid.vue"
owners:
  - "김주혜"
  - "오정훈"
  - "박성훈"
features:
  - "F-06"
  - "P-6"
tags:
  - "dispatch-ai/모듈"
  - "layer/화면"
  - "feature/F-06"
  - "feature/P-6"
  - "owner/김주혜"
  - "owner/오정훈"
---

# PanelGrid.vue

> [!info] 이 파일 한눈에
> **하는 일** — 패널 격자: 끌어 이동·크기 조절·키보드 이동
> **어느 기능의 일부인가** — [[F-06 대시보드 화면]] (초기 구현(공통)) · [[P-6 내 화면 탭·디자인]] (박성훈)
> **어디에 있나** — [[화면 계층]]: Vue 3 + Vite 패널 대시보드. API 호출은 api.js 한 곳에서만 함
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[박성훈]] · 커밋으로 고친 사람 [[김주혜]], [[오정훈]], [[박성훈]]

- 원문: [frontend/src/components/PanelGrid.vue](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/frontend/src/components/PanelGrid.vue) (178줄)
- 계층: [[화면 계층]]
- 기능: [[F-06 대시보드 화면]] · [[P-6 내 화면 탭·디자인]]
- 고친 사람 (커밋 많은 순): [[김주혜]], [[오정훈]], [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_PanelGrid_2evue["PanelGrid.vue"]:::me
    n_Dashboard_2evue["Dashboard.vue"]:::fe --> n_PanelGrid_2evue
    n_PanelGrid_2evue --> n_layout_2ejs["layout.js"]:::fe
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

- 이 파일이 쓰는 것: [[layout.js]]
- 이 파일을 쓰는 것: [[Dashboard.vue]]
