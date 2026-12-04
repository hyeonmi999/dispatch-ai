---
generated: dispatch-ai-vault
kind: "모듈"
layer: "공통 계층"
source: "app/core/prompts.py"
owners:
  - "오정훈"
features:
  - "F-05"
  - "F-25"
  - "F-26"
aliases:
  - "prompts.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/공통"
  - "feature/F-05"
  - "feature/F-25"
  - "feature/F-26"
  - "owner/오정훈"
---

# app.core.prompts

> [!info] 이 파일 한눈에
> **하는 일** — 시스템 프롬프트 모음 (프롬프트는 이 파일 한 곳)
> **어느 기능의 일부인가** — [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통)) · [[F-25 배차 상담 챗봇]] (오정훈) · [[F-26 법규 답변 정확도 개선]] (오정훈)
> **어디에 있나** — [[공통 계층]]: 도메인과 무관한 처리: 어댑터 인터페이스·레지스트리, RAG, LLM, 권고 공통, 챗봇
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [app/core/prompts.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/prompts.py) (63줄)
- 계층: [[공통 계층]]
- 기능: [[F-05 법규 질의응답 (RAG)]] · [[F-25 배차 상담 챗봇]] · [[F-26 법규 답변 정확도 개선]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2ecore_2eprompts["core.prompts"]:::me
    n_app_2ecore_2eagent["core.agent"]:::code --> n_app_2ecore_2eprompts
    n_app_2ecore_2erag["core.rag"]:::code --> n_app_2ecore_2eprompts
    n_scripts_2eeval_5frouter["eval_router"]:::code --> n_app_2ecore_2eprompts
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

- 이 파일이 쓰는 것: [[app.config]]
- 이 파일을 쓰는 것: [[app.core.agent]] · [[app.core.rag]] · [[scripts.eval_router]]

## 쓰는 설정값

`NOT_FOUND_ANSWER` — [[설정값 보기]]
