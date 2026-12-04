---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_rag_evaluation.py"
owners:
  - "김주혜"
features:
  - "F-05"
  - "F-26"
  - "F-32"
aliases:
  - "test_rag_evaluation.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-05"
  - "feature/F-26"
  - "feature/F-32"
  - "owner/김주혜"
---

# tests.test_rag_evaluation

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-05 법규 질의응답 (RAG)]] (초기 구현(공통)) · [[F-26 법규 답변 정확도 개선]] (오정훈) · [[F-32 법규 질의응답 채점 문제집]] (김주혜)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[오정훈]], [[김주혜]] · 커밋으로 고친 사람 [[김주혜]]

- 원문: [tests/test_rag_evaluation.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py) (125줄)
- 계층: [[테스트]]
- 기능: [[F-05 법규 질의응답 (RAG)]] · [[F-26 법규 답변 정확도 개선]] · [[F-32 법규 질의응답 채점 문제집]]
- 고친 사람 (커밋 많은 순): [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5frag_5fevaluation["tests.test_rag_evaluation"]:::me
    n_tests_2etest_5frag_5fevaluation --> n_app_2ecore_2erag["core.rag"]:::code
    n_tests_2etest_5frag_5fevaluation --> n_scripts_2eeval_5frag["eval_rag"]:::code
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

- 이 파일이 쓰는 것: [[app.core.rag]] · [[scripts.eval_rag]]

## 테스트 함수 (10개)

- `test_normalized_accepts_equivalent_notation`
- `test_normalized_does_not_change_numbers_or_units`
- `test_forbidden_words_are_normalized_too`
- `test_additional_criteria_reject_incomplete_a4_without_editing_baseline`
- `test_refusals_keep_existing_found_rule`
- `test_normalization_preserves_sign_and_limit_direction`
- `test_invalid_dataset_is_rejected`
- `test_check_only_does_not_load_models`
- `test_literal_reproduces_previously_recorded_judgments`
- `test_all_answer_gold_references_match_real_chunks`

## 주요 정의

- def [`sample_model`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L6)
- def [`item`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L11)
- def [`response`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L15)
- def [`test_normalized_accepts_equivalent_notation`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L27)
- def [`test_normalized_does_not_change_numbers_or_units`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L40)
- def [`test_forbidden_words_are_normalized_too`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L44)
- def [`test_additional_criteria_reject_incomplete_a4_without_editing_baseline`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L50)
- def [`test_refusals_keep_existing_found_rule`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L64)
- def [`test_normalization_preserves_sign_and_limit_direction`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L71)
- def [`test_invalid_dataset_is_rejected`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L77)
- def [`test_check_only_does_not_load_models`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L83)
- def [`test_literal_reproduces_previously_recorded_judgments`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L98)
- def [`test_all_answer_gold_references_match_real_chunks`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_rag_evaluation.py#L113)
