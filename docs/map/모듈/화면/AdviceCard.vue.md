---
generated: dispatch-ai-vault
kind: "모듈"
layer: "화면 계층"
source: "frontend/src/components/AdviceCard.vue"
owners:
  - "박성훈"
features:
  - "F-04"
  - "F-07"
tags:
  - "dispatch-ai/모듈"
  - "layer/화면"
  - "feature/F-04"
  - "feature/F-07"
  - "owner/박성훈"
---

# AdviceCard.vue

> [!info] 이 파일 한눈에
> **하는 일** — 권고 1건: 근거·신뢰도·승인/보류/반려
> **어느 기능의 일부인가** — [[F-04 규칙 기반 배차 권고]] (초기 구현(공통)) · [[F-07 권고 검토·이력]] (초기 구현(공통))
> **어디에 있나** — [[화면 계층]]: Vue 3 + Vite 패널 대시보드. API 호출은 api.js 한 곳에서만 함
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [frontend/src/components/AdviceCard.vue](https://github.com/hyeonmi999/dispatch-ai/blob/dev/frontend/src/components/AdviceCard.vue) (151줄)
- 계층: [[화면 계층]]
- 기능: [[F-04 규칙 기반 배차 권고]] · [[F-07 권고 검토·이력]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_AdviceCard_2evue["AdviceCard.vue"]:::me
    n_BatchAdvice_2evue["BatchAdvice.vue"]:::fe --> n_AdviceCard_2evue
    n_AdviceCard_2evue --> n_SourceList_2evue["SourceList.vue"]:::fe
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

- `GET /api/advisories/{advisory_id}` → [[app.api.routes]] [`advisory_detail`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L206)
- `POST /api/advisories/{advisory_id}/review` → [[app.api.routes]] [`review`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L216)

## 의존

- 이 파일이 쓰는 것: [[SourceList.vue]] · [[api.js]]
- 이 파일을 쓰는 것: [[BatchAdvice.vue]]
