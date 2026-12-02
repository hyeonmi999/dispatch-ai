---
generated: dispatch-ai-vault
kind: "모듈"
layer: "공통 계층"
source: "app/core/agent.py"
owners:
  - "오정훈"
  - "김주혜"
features:
  - "F-25"
aliases:
  - "agent.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/공통"
  - "feature/F-25"
  - "owner/오정훈"
  - "owner/김주혜"
---

# app.core.agent

> [!info] 이 파일 한눈에
> **하는 일** — 배차 상담 챗봇: 값 뽑기 → 기능 고르기(키워드 규칙, 선택적 LLM) → 기능 부르기 → 문장 틀 → 숫자 검증
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[공통 계층]]: 도메인과 무관한 처리: 어댑터 인터페이스·레지스트리, RAG, LLM, 권고 공통, 챗봇
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]], [[김주혜]]

- 원문: [app/core/agent.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py) (1153줄)
- 계층: [[공통 계층]]
- 기능: [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2ecore_2eagent["core.agent"]:::me
    n_app_2eapi_2eroutes["api.routes"]:::api --> n_app_2ecore_2eagent
    n_scripts_2eeval_5fagent["eval_agent"]:::code --> n_app_2ecore_2eagent
    n_scripts_2eeval_5fbaseline["eval_baseline"]:::code --> n_app_2ecore_2eagent
    n_scripts_2eeval_5fchat_5fnote["eval_chat_note"]:::code --> n_app_2ecore_2eagent
    n_scripts_2eeval_5flatency["eval_latency"]:::code --> n_app_2ecore_2eagent
    n_scripts_2eeval_5frewrite_5fguard["eval_rewrite_guard"]:::code --> n_app_2ecore_2eagent
    n_scripts_2eeval_5frouter["eval_router"]:::code --> n_app_2ecore_2eagent
    n_app_2ecore_2eagent --> n_app_2ecore_2edomain["core.domain"]:::code
    n_app_2ecore_2eagent --> n_app_2ecore_2ellm["core.llm"]:::code
    n_app_2ecore_2eagent --> n_app_2ecore_2eprompts["core.prompts"]:::code
    tests_n["테스트 10개가 import"]:::more -.-> n_app_2ecore_2eagent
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.domain]] · [[app.core.llm]] · [[app.core.prompts]]
- 이 파일을 쓰는 것: [[app.api.routes]] · [[scripts.eval_agent]] · [[scripts.eval_baseline]] · [[scripts.eval_chat_note]] · [[scripts.eval_latency]] · [[scripts.eval_rewrite_guard]] · [[scripts.eval_router]]

## 이 파일을 import하는 테스트

[[tests.test_bus_documents]] · [[tests.test_chat]] · [[tests.test_chat_drift]] · [[tests.test_chat_note]] · [[tests.test_chat_router_llm]] · [[tests.test_chat_routing_f33]] · [[tests.test_eval_router]] · [[tests.test_guide]] · [[tests.test_guide_walk]] · [[tests.test_review_fixes]]

## 쓰는 설정값

`CHAT_DRIFT_WEEKS` · `CHAT_NOTE_MARK` · `CHAT_NOTE_MAX` · `CHAT_ROUTER_MAX_TOKENS` · `GUIDE_START_HOUR_NOTE` · `GUIDE_WALK_M_PER_MIN` · `NOT_FOUND_ANSWER` · `RAG_TOP_K` — [[설정값 보기]]

## 주요 정의

- def [`classify`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L119)
- def [`extract`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L200)
- def [`extract_places`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L290)
- def [`verify_numbers`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L349)
- def [`same_numbers`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L428)
- def [`keeps_meaning`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L517)
- def [`safe_note`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L901)
- def [`route_label`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L935)
- def [`run`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/agent.py#L967)
- 그 밖에 내부 함수(`_`로 시작) 31개

## 이 파일이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#배차 상담 챗봇|배차 상담 챗봇]]
- 요청 흐름: [[요청 흐름 보기#모델 점검·재학습 권고|모델 점검·재학습 권고]]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#숫자는 LLM이 만들지 않음|숫자는 LLM이 만들지 않음]]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#숫자 검증|숫자 검증]]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#기능 선택은 키워드 규칙 먼저|기능 선택은 키워드 규칙 먼저]]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#빠진 값은 되묻고, 범위 밖은 부르지 않음|빠진 값은 되묻고, 범위 밖은 부르지 않음]]
