---
generated: dispatch-ai-vault
kind: "모듈"
layer: "화면 계층"
source: "frontend/src/components/AdvicePanel.vue"
owners:
  - "박성훈"
features:
  - "F-04"
tags:
  - "dispatch-ai/모듈"
  - "layer/화면"
  - "feature/F-04"
  - "owner/박성훈"
---

# AdvicePanel.vue

> [!info] 이 파일 한눈에
> **하는 일** — 선택 시간대 전체 노선 권고 목록
> **어느 기능의 일부인가** — [[F-04 규칙 기반 배차 권고]] (초기 구현(공통))
> **어디에 있나** — [[화면 계층]]: Vue 3 + Vite 패널 대시보드. API 호출은 api.js 한 곳에서만 함
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [frontend/src/components/AdvicePanel.vue](https://github.com/hyeonmi999/dispatch-ai/blob/dev/frontend/src/components/AdvicePanel.vue) (90줄)
- 계층: [[화면 계층]]
- 기능: [[F-04 규칙 기반 배차 권고]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_AdvicePanel_2evue["AdvicePanel.vue"]:::me
    n_Dashboard_2evue["Dashboard.vue"]:::fe --> n_AdvicePanel_2evue
    n_AdvicePanel_2evue --> n_BatchAdvice_2evue["BatchAdvice.vue"]:::fe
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

- `GET /api/advisories/batches/{batch_id}` → [[app.api.routes]] [`advisory_batch`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L196)
- `POST /api/bus/advise/all` → [[app.domains.bus.adapter]] [`advise_all`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L546)

## 의존

- 이 파일이 쓰는 것: [[BatchAdvice.vue]] · [[api.js]]
- 이 파일을 쓰는 것: [[Dashboard.vue]]
