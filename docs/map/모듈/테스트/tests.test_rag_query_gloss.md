---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_rag_query_gloss.py"
owners:
  - "오정훈"
features:
  - "F-05"
aliases:
  - "test_rag_query_gloss.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-05"
  - "owner/오정훈"
---

# tests.test_rag_query_gloss

> [!info] 이 파일 한눈에
> **하는 일** — 검색어 풀어 쓰기 (오정훈, 이슈 #83)
> **어느 기능의 일부인가** — [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통))
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_rag_query_gloss.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_rag_query_gloss.py) (57줄)
- 계층: [[테스트]]
- 기능: [[F-05 법규 질의응답 (RAG)]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5frag_5fquery_5fgloss["tests.test_rag_query_gloss"]:::me
    n_tests_2etest_5frag_5fquery_5fgloss --> n_app_2ecore_2erag["core.rag"]:::code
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

## 테스트 함수 (2개)

- `test_gloss_spells_out_field_words`
- `test_only_search_sees_the_gloss`

## 주요 정의

- def [`sample_model`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_rag_query_gloss.py#L14)
- def [`test_gloss_spells_out_field_words`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_rag_query_gloss.py#L19)
- class [`RecordingEmbeddings`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_rag_query_gloss.py#L27)
    - [embed_documents](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_rag_query_gloss.py#L34) · [embed_query](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_rag_query_gloss.py#L37)
- def [`test_only_search_sees_the_gloss`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_rag_query_gloss.py#L42)
