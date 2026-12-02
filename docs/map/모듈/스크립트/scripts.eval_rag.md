---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/eval_rag.py"
owners:
  - "오정훈"
  - "김주혜"
  - "박성훈"
features:
  - "F-26"
  - "F-32"
aliases:
  - "eval_rag.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-26"
  - "feature/F-32"
  - "owner/오정훈"
  - "owner/김주혜"
---

# scripts.eval_rag

> [!info] 이 파일 한눈에
> **하는 일** — 규정 질의응답(RAG) 평가 — 문항 수는 문제집에서 집계 (eval/rag_eval.json)
> **어느 기능의 일부인가** — [[F-26 법규 답변 정확도 개선]] (오정훈) · [[F-32 법규 질의응답 채점 문제집]] (김주혜)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[오정훈]], [[김주혜]] · 커밋으로 고친 사람 [[오정훈]], [[김주혜]], [[박성훈]]

- 원문: [scripts/eval_rag.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rag.py) (251줄)
- 계층: [[배치·도구]]
- 기능: [[F-26 법규 답변 정확도 개선]] · [[F-32 법규 질의응답 채점 문제집]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[김주혜]], [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2eeval_5frag["eval_rag"]:::me
    n_scripts_2eeval_5fbaseline["eval_baseline"]:::code --> n_scripts_2eeval_5frag
    n_scripts_2eeval_5frag --> n_app_2ecore_2ellm["core.llm"]:::code
    n_scripts_2eeval_5frag --> n_app_2ecore_2erag["core.rag"]:::code
    tests_n["테스트 1개가 import"]:::more -.-> n_scripts_2eeval_5frag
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.llm]] · [[app.core.rag]]
- 이 파일을 쓰는 것: [[scripts.eval_baseline]]

## 이 파일을 import하는 테스트

[[tests.test_rag_evaluation]]

## 쓰는 설정값

`DOCS_DIR` · `NOT_FOUND_ANSWER` · `RAG_TOP_K` — [[설정값 보기]]

## 주요 정의

- def [`normalize_notation`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rag.py#L31)
- def [`validate_items`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rag.py#L53)
- def [`judge`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rag.py#L86)
- def [`retrieval_rank`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rag.py#L112)
- def [`retrieval_eval`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rag.py#L120)
- def [`main_retrieval`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rag.py#L151)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/eval_rag.py#L170)
- 그 밖에 내부 함수(`_`로 시작) 3개
