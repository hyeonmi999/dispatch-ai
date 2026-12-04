---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_rag_search_units.py"
owners:
  - "오정훈"
features:
  - "F-05"
  - "F-26"
aliases:
  - "test_rag_search_units.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-05"
  - "feature/F-26"
  - "owner/오정훈"
---

# tests.test_rag_search_units

> [!info] 이 파일 한눈에
> **하는 일** — 검색용 세부 글 (오정훈, 계획서 oh-evaluation.md Task E-8)
> **어느 기능의 일부인가** — [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통)) · [[F-26 법규 답변 정확도 개선]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_rag_search_units.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py) (128줄)
- 계층: [[테스트]]
- 기능: [[F-05 법규 질의응답 (RAG)]] · [[F-26 법규 답변 정확도 개선]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5frag_5fsearch_5funits["tests.test_rag_search_units"]:::me
    n_tests_2etest_5frag_5fsearch_5funits --> n_app_2ecore_2erag["core.rag"]:::code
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

- 이 파일이 쓰는 것: [[app.core.rag]]

## 테스트 함수 (6개)

- `test_search_units_keep_whole_chunk_first_and_add_focused_pieces`
- `test_split_hierarchy_default_limit_is_unchanged`
- `test_buried_sentence_is_found_through_focused_unit`
- `test_one_chunk_appears_once_and_k_counts_chunks`
- `test_focused_units_follow_document_grade`
- `test_index_without_unit_setting_is_kept_when_setting_is_off`

## 주요 정의

- def [`sample_model`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py#L17)
- class [`DensityEmbeddings`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py#L22)
    - [embed_documents](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py#L26) · [embed_query](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py#L29) · [_vector](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py#L33)
- def [`test_search_units_keep_whole_chunk_first_and_add_focused_pieces`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py#L52)
- def [`test_split_hierarchy_default_limit_is_unchanged`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py#L67)
- def [`test_buried_sentence_is_found_through_focused_unit`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py#L74)
- def [`test_one_chunk_appears_once_and_k_counts_chunks`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py#L90)
- def [`test_focused_units_follow_document_grade`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py#L106)
- def [`test_index_without_unit_setting_is_kept_when_setting_is_off`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_search_units.py#L116)
- 그 밖에 내부 함수(`_`로 시작) 1개
