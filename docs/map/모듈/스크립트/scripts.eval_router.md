---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/eval_router.py"
owners:
  - "오정훈"
features:
  - "F-25"
aliases:
  - "eval_router.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-25"
  - "owner/오정훈"
---

# scripts.eval_router

> [!info] 이 파일 한눈에
> **하는 일** — 챗봇 기능 선택의 일반화 채점 (계획서 oh-evaluation.md Task E-3)
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [scripts/eval_router.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py) (298줄)
- 계층: [[배치·도구]]
- 기능: [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2eeval_5frouter["eval_router"]:::me
    n_scripts_2eeval_5frouter --> n_app_2ecore_2eagent["core.agent"]:::code
    n_scripts_2eeval_5frouter --> n_app_2ecore_2ellm["core.llm"]:::code
    n_scripts_2eeval_5frouter --> n_app_2ecore_2eprompts["core.prompts"]:::code
    n_scripts_2eeval_5frouter --> n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code
    n_scripts_2eeval_5frouter --> n_scripts_2eeval_5fagent["eval_agent"]:::code
    tests_n["테스트 2개가 import"]:::more -.-> n_scripts_2eeval_5frouter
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.agent]] · [[app.core.llm]] · [[app.core.prompts]] · [[app.domains.bus.adapter]] · [[scripts.eval_agent]]

## 이 파일을 import하는 테스트

[[tests.test_chat_router_llm]] · [[tests.test_eval_router]]

## 쓰는 설정값

`CHAT_ROUTER_MAX_TOKENS` — [[설정값 보기]]

## 주요 정의

- def [`load_items`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py#L48)
- def [`slots_ok`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py#L70)
- def [`expected_label`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py#L76)
- def [`keyword_label`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py#L84)
- def [`load_negatives`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py#L91)
- def [`picked_label`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py#L98)
- def [`run_picked`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py#L107)
- def [`summarize_negatives`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py#L126)
- def [`llm_label`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py#L138)
- def [`summarize`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py#L143)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/eval_router.py#L174)
