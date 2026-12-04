---
generated: dispatch-ai-vault
kind: "모듈"
layer: "공통 계층"
source: "app/core/rag.py"
owners:
  - "오정훈"
  - "김주혜"
  - "박성훈"
features:
  - "F-05"
  - "F-26"
  - "F-37"
aliases:
  - "rag.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/공통"
  - "feature/F-05"
  - "feature/F-26"
  - "feature/F-37"
  - "owner/오정훈"
  - "owner/김주혜"
---

# app.core.rag

> [!info] 이 파일 한눈에
> **하는 일** — KnowledgeBase: 문서 로드·조항 계층 분할·FAISS 색인·열람 등급 거르기·근거 기반 답변·외부 전송 차단
> **어느 기능의 일부인가** — [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통)) · [[F-26 법규 답변 정확도 개선]] (오정훈) · [[F-37 문서 열람 등급 제한]] (김주혜)
> **어디에 있나** — [[공통 계층]]: 도메인과 무관한 처리: 어댑터 인터페이스·레지스트리, RAG, LLM, 권고 공통, 챗봇
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[오정훈]], [[김주혜]] · 커밋으로 고친 사람 [[오정훈]], [[김주혜]], [[박성훈]]

- 원문: [app/core/rag.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py) (559줄)
- 계층: [[공통 계층]]
- 기능: [[F-05 법규 질의응답 (RAG)]] · [[F-26 법규 답변 정확도 개선]] · [[F-37 문서 열람 등급 제한]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[김주혜]], [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2ecore_2erag["core.rag"]:::me
    n_app_2ecore_2eadvisor["core.advisor"]:::code --> n_app_2ecore_2erag
    n_app_2ecore_2edomain["core.domain"]:::code --> n_app_2ecore_2erag
    n_scripts_2ebuild_5findex["build_index"]:::code --> n_app_2ecore_2erag
    n_scripts_2ebuild_5flora_5fdata["build_lora_data"]:::code --> n_app_2ecore_2erag
    n_scripts_2eeval_5fbaseline["eval_baseline"]:::code --> n_app_2ecore_2erag
    n_scripts_2eeval_5frag["eval_rag"]:::code --> n_app_2ecore_2erag
    n_scripts_2eexperiment_5fretrieval["experiment_retrieval"]:::code --> n_app_2ecore_2erag
    n_app_2ecore_2erag --> n_app_2ecore_2edocuments["core.documents"]:::code
    n_app_2ecore_2erag --> n_app_2ecore_2ellm["core.llm"]:::code
    n_app_2ecore_2erag --> n_app_2ecore_2eprompts["core.prompts"]:::code
    n_app_2ecore_2erag --> n_app_2ecore_2eschemas["core.schemas"]:::code
    tests_n["테스트 4개가 import"]:::more -.-> n_app_2ecore_2erag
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.documents]] · [[app.core.llm]] · [[app.core.prompts]] · [[app.core.schemas]]
- 이 파일을 쓰는 것: [[app.core.advisor]] · [[app.core.domain]] · [[scripts.build_index]] · [[scripts.build_lora_data]] · [[scripts.eval_baseline]] · [[scripts.eval_rag]] · [[scripts.experiment_retrieval]]

## 이 파일을 import하는 테스트

[[tests.test_bus_documents]] · [[tests.test_rag_evaluation]] · [[tests.test_rag_search_units]] · [[tests.test_review_fixes]]

## 쓰는 설정값

`BGE_EMBEDDING_MODEL_NAME` · `DOCUMENT_PUBLIC_GRADE` · `EXTERNAL_BLOCK_NOTE` · `EXTERNAL_EMBEDDING` · `EXTERNAL_EMBEDDING_BLOCK_MESSAGE` · `EXTERNAL_LLM` · `HF_CACHE_DIR` · `NOT_FOUND_ANSWER` · `OPENAI_API_KEY` · `OPENAI_EMBEDDING_MODEL_NAME` · `RAG_DOCUMENT_SUFFIXES` · `RAG_ROLE_OVERFETCH` · `RAG_SCORE_THRESHOLD` · `RAG_SEARCH_UNIT_LIMIT` · `RAG_TOP_K` · `ROLE_GRADES` · `VECTORSTORE_DIR` — [[설정값 보기]]

## 주요 정의

- def [`get_embedder`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L67)
- def [`clean_title`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L107)
- def [`split_long`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L112)
- def [`split_hierarchy`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L158)
- def [`search_units`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L184)
- def [`load_pdf_articles`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L199)
- def [`load_txt`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L249)
- def [`load_documents`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L266)
- def [`docs_fingerprint`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L304)
- def [`has_non_public_documents`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L322)
- class [`KnowledgeBase`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L330)
    - [index_dir](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L337) · [has_docs](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L340) · [status](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L343) · [_guard_external_embedding](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L355) · [build](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L360) · [_index_is_fresh](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L397) · [index_needs_rebuild](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L407) · [get_store](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L410) · [search](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L441) · [ask](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L485) · [_source](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L535) · [_result](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/core/rag.py#L548)
- 그 밖에 내부 함수(`_`로 시작) 1개

## 이 파일이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#배차 권고|배차 권고]]
- 요청 흐름: [[요청 흐름 보기#규정 질의응답|규정 질의응답]]
- 요청 흐름: [[요청 흐름 보기#법규 문서 관리와 열람 등급|법규 문서 관리와 열람 등급]]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#근거가 없으면 '찾을 수 없음'|근거가 없으면 '찾을 수 없음']]
- AI 신뢰 장치: [[AI 신뢰 장치 보기#열람 등급과 외부 전송 차단|열람 등급과 외부 전송 차단]]
