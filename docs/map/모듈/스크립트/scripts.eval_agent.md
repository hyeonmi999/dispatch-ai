---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/eval_agent.py"
owners:
  - "김주혜"
  - "오정훈"
features:
  - "F-25"
  - "F-33"
aliases:
  - "eval_agent.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-25"
  - "feature/F-33"
  - "owner/김주혜"
  - "owner/오정훈"
---

# scripts.eval_agent

> [!info] 이 파일 한눈에
> **하는 일** — 배차 상담 챗봇 채점 (F-33 문제집) — 질문마다 맞는 기능을 불렀는지 확인
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈) · [[F-33 챗봇 채점 문제집]] (김주혜)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[오정훈]], [[김주혜]] · 커밋으로 고친 사람 [[김주혜]], [[오정훈]]

- 원문: [scripts/eval_agent.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_agent.py) (175줄)
- 계층: [[배치·도구]]
- 기능: [[F-25 배차 상담 챗봇]] · [[F-33 챗봇 채점 문제집]]
- 고친 사람 (커밋 많은 순): [[김주혜]], [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2eeval_5fagent["eval_agent"]:::me
    n_scripts_2eeval_5fbaseline["eval_baseline"]:::code --> n_scripts_2eeval_5fagent
    n_scripts_2eeval_5frouter["eval_router"]:::code --> n_scripts_2eeval_5fagent
    n_scripts_2eeval_5fagent --> n_app_2ecore_2eagent["core.agent"]:::code
    n_scripts_2eeval_5fagent --> n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code
    tests_n["테스트 1개가 import"]:::more -.-> n_scripts_2eeval_5fagent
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

- 이 파일이 쓰는 것: [[app.core.agent]] · [[app.domains.bus.adapter]]
- 이 파일을 쓰는 것: [[scripts.eval_baseline]] · [[scripts.eval_router]]

## 이 파일을 import하는 테스트

[[tests.test_eval_agent_format]]

## 주요 정의

- def [`expected_tools`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_agent.py#L37)
- def [`keyword_rules`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_agent.py#L60)
- def [`validate_items`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_agent.py#L72)
- def [`judge`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_agent.py#L94)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_agent.py#L119)
