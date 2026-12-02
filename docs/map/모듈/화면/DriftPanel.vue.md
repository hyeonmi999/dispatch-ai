---
generated: dispatch-ai-vault
kind: "모듈"
layer: "화면 계층"
source: "frontend/src/components/DriftPanel.vue"
owners:
  - "박성훈"
features:
  - "R-3"
tags:
  - "dispatch-ai/모듈"
  - "layer/화면"
  - "feature/R-3"
  - "owner/박성훈"
---

# DriftPanel.vue

> [!info] 이 파일 한눈에
> **하는 일** — 모델 점검: 주별 예측 오차와 재학습 권고 검토
> **어느 기능의 일부인가** — [[R-3 모델 점검·재학습 권고]] (박성훈)
> **어디에 있나** — [[화면 계층]]: Vue 3 + Vite 패널 대시보드. API 호출은 api.js 한 곳에서만 함
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [frontend/src/components/DriftPanel.vue](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/frontend/src/components/DriftPanel.vue) (176줄)
- 계층: [[화면 계층]]
- 기능: [[R-3 모델 점검·재학습 권고]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_DriftPanel_2evue["DriftPanel.vue"]:::me
    n_Dashboard_2evue["Dashboard.vue"]:::fe --> n_DriftPanel_2evue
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

- `GET /api/bus/drift` → [[app.domains.bus.adapter]] [`drift_checks`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L450)
- `POST /api/bus/drift/{check_id}/review` → [[app.domains.bus.adapter]] [`review_drift`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L462)

## 의존

- 이 파일이 쓰는 것: [[api.js]]
- 이 파일을 쓰는 것: [[Dashboard.vue]]
