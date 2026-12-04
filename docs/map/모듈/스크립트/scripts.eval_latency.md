---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/eval_latency.py"
owners:
  - "오정훈"
features:
  - "F-25"
aliases:
  - "eval_latency.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-25"
  - "owner/오정훈"
---

# scripts.eval_latency

> [!info] 이 파일 한눈에
> **하는 일** — 챗봇 기능별 응답 시간 + OpenAI 사용 시 토큰 수·월 운영비 추정 (docs/plans/oh-evaluation.md Task S-2)
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [scripts/eval_latency.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_latency.py) (193줄)
- 계층: [[배치·도구]]
- 기능: [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2eeval_5flatency["eval_latency"]:::me
    n_scripts_2eeval_5flatency --> n_app_2ecore_2eagent["core.agent"]:::code
    n_scripts_2eeval_5flatency --> n_app_2ecore_2ellm["core.llm"]:::code
    n_scripts_2eeval_5flatency --> n_app_2emain["main"]:::api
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
- `GET /api/bus/routes/{route}/geometry` → [[app.domains.bus.adapter]] [`geometry`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L348)
- `POST /api/{domain}/chat` → [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L131)

## 의존

- 이 파일이 쓰는 것: [[app.core.agent]] · [[app.core.llm]] · [[app.main]]

## 주요 정의

- def [`questions`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_latency.py#L42)
- def [`call`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_latency.py#L57)
- def [`measure`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_latency.py#L66)
- def [`count_tokens`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_latency.py#L86)
- def [`stored_answer_tokens`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_latency.py#L114)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_latency.py#L123)
