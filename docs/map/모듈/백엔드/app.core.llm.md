---
generated: dispatch-ai-vault
kind: "모듈"
layer: "공통 계층"
source: "app/core/llm.py"
owners:
  - "박성훈"
features:
  - "F-05"
  - "F-25"
aliases:
  - "llm.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/공통"
  - "feature/F-05"
  - "feature/F-25"
  - "owner/박성훈"
---

# app.core.llm

> [!info] 이 파일 한눈에
> **하는 일** — LLM 선택: Qwen3 로컬(GPU/MPS) 또는 OpenAI. 키가 없으면 LLMConfigError
> **어느 기능의 일부인가** — [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통)) · [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[공통 계층]]: 도메인과 무관한 처리: 어댑터 인터페이스·레지스트리, RAG, LLM, 권고 공통, 챗봇
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[오정훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/core/llm.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/llm.py) (185줄)
- 계층: [[공통 계층]]
- 기능: [[F-05 법규 질의응답 (RAG)]] · [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2ecore_2ellm["core.llm"]:::me
    n_app_2eapi_2eroutes["api.routes"]:::api --> n_app_2ecore_2ellm
    n_app_2ecore_2eagent["core.agent"]:::code --> n_app_2ecore_2ellm
    n_app_2ecore_2erag["core.rag"]:::code --> n_app_2ecore_2ellm
    n_app_2emain["main"]:::api --> n_app_2ecore_2ellm
    n_scripts_2eeval_5fbaseline["eval_baseline"]:::code --> n_app_2ecore_2ellm
    n_scripts_2eeval_5flatency["eval_latency"]:::code --> n_app_2ecore_2ellm
    n_scripts_2eeval_5frag["eval_rag"]:::code --> n_app_2ecore_2ellm
    n_scripts_2eeval_5frouter["eval_router"]:::code --> n_app_2ecore_2ellm
    n_scripts_2eexperiment_5fretrieval["experiment_retrieval"]:::code --> n_app_2ecore_2ellm
    n_scripts_2efinetune_5flora["finetune_lora"]:::code --> n_app_2ecore_2ellm
    tests_n["테스트 2개가 import"]:::more -.-> n_app_2ecore_2ellm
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
- 이 파일을 쓰는 것: [[app.api.routes]] · [[app.core.agent]] · [[app.core.rag]] · [[app.main]] · [[scripts.eval_baseline]] · [[scripts.eval_latency]] · [[scripts.eval_rag]] · [[scripts.eval_router]] · [[scripts.experiment_retrieval]] · [[scripts.finetune_lora]]

## 이 파일을 import하는 테스트

[[tests.test_api]] · [[tests.test_bus_documents]]

## 쓰는 설정값

`HF_CACHE_DIR` · `HF_TOKEN` · `LOCAL_ADAPTER` · `LOCAL_MODEL_NAME` · `MAX_NEW_TOKENS` · `OPENAI_API_KEY` · `OPENAI_MODEL_NAME` · `REPETITION_PENALTY` — [[설정값 보기]]

## 주요 정의

- class [`LLMConfigError`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/llm.py#L28)
- def [`get_device`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/llm.py#L42)
- def [`set_local_model`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/llm.py#L62)
- def [`load_local_llm`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/llm.py#L70)
- def [`is_local_loaded`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/llm.py#L111)
- def [`generate_local`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/llm.py#L115)
- def [`generate_openai`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/llm.py#L150)
- def [`generate`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/llm.py#L170)
- def [`llm_status`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/llm.py#L178)

## 이 파일이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#규정 질의응답|규정 질의응답]]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#오류는 한 형식으로|오류는 한 형식으로]]
