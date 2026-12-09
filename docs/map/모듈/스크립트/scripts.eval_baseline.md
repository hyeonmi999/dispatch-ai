---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/eval_baseline.py"
owners:
  - "오정훈"
features:
  - "F-25"
aliases:
  - "eval_baseline.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-25"
  - "owner/오정훈"
---

# scripts.eval_baseline

> [!info] 이 파일 한눈에
> **하는 일** — 기준선 비교: "LLM 단독" 대 이 서비스 (계획서 oh-evaluation.md Task E-13)
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [scripts/eval_baseline.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py) (361줄)
- 계층: [[배치·도구]]
- 기능: [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2eeval_5fbaseline["eval_baseline"]:::me
    n_scripts_2eeval_5fbaseline --> n_app_2ecore_2eagent["core.agent"]:::code
    n_scripts_2eeval_5fbaseline --> n_app_2ecore_2ellm["core.llm"]:::code
    n_scripts_2eeval_5fbaseline --> n_app_2ecore_2erag["core.rag"]:::code
    n_scripts_2eeval_5fbaseline --> n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code
    n_scripts_2eeval_5fbaseline --> n_app_2edomains_2ebus_2eguide["bus.guide"]:::code
    n_scripts_2eeval_5fbaseline --> n_scripts_2eeval_5fagent["eval_agent"]:::code
    n_scripts_2eeval_5fbaseline --> n_scripts_2eeval_5frag["eval_rag"]:::code
    tests_n["테스트 1개가 import"]:::more -.-> n_scripts_2eeval_5fbaseline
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.agent]] · [[app.core.llm]] · [[app.core.rag]] · [[app.domains.bus.adapter]] · [[app.domains.bus.guide]] · [[scripts.eval_agent]] · [[scripts.eval_rag]]

## 이 파일을 import하는 테스트

[[tests.test_eval_baseline]]

## 쓰는 설정값

`GUIDE_PLACE_M` · `GUIDE_WALK_M` · `NOT_FOUND_ANSWER` — [[설정값 보기]]

## 주요 정의

- def [`keys_of`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L70)
- def [`same`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L83)
- def [`routes_in`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L91)
- def [`feasible_routes`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L103)
- class [`AnswerCache`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L119)
    - [get](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L126)
- def [`ask_llm`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L134)
- def [`chat_prompt`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L139)
- def [`judge_chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L146)
- def [`service_check`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L188)
- def [`run_chat`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L215)
- def [`run_rag`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L283)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_baseline.py#L318)
