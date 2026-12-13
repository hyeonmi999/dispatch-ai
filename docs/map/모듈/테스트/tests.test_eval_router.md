---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_eval_router.py"
owners:
  - "오정훈"
features:
  - "F-25"
aliases:
  - "test_eval_router.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-25"
  - "owner/오정훈"
---

# tests.test_eval_router

> [!info] 이 파일 한눈에
> **하는 일** — 기능 선택 일반화 채점기 (오정훈, 계획서 oh-evaluation.md Task E-3)
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_eval_router.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py) (120줄)
- 계층: [[테스트]]
- 기능: [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5feval_5frouter["tests.test_eval_router"]:::me
    n_tests_2etest_5feval_5frouter --> n_app_2ecore_2eagent["core.agent"]:::code
    n_tests_2etest_5feval_5frouter --> n_scripts_2eeval_5frouter["eval_router"]:::code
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

- 이 파일이 쓰는 것: [[app.core.agent]] · [[scripts.eval_router]]

## 테스트 함수 (10개)

- `test_expected_label_per_item_kind`
- `test_keyword_label_reads_the_service_response`
- `test_llm_label`
- `test_router_prompt_lists_every_service_tool`
- `test_summary_counts_what_was_lost_on_paraphrase`
- `test_ambiguous_items_are_scored_separately_and_original_score_is_kept`
- `test_slots_are_checked_apart_from_the_function`
- `test_picked_label_counts_asking_back_by_the_chosen_function`
- `test_negative_file_format`
- `test_negative_summary_counts_false_positives_to_the_trigger`

## 주요 정의

- def [`sample_model`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py#L15)
- def [`test_expected_label_per_item_kind`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py#L20)
- def [`test_keyword_label_reads_the_service_response`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py#L26)
- def [`test_llm_label`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py#L36)
- def [`test_router_prompt_lists_every_service_tool`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py#L40)
- def [`test_summary_counts_what_was_lost_on_paraphrase`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py#L45)
- def [`test_ambiguous_items_are_scored_separately_and_original_score_is_kept`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py#L59)
- def [`test_slots_are_checked_apart_from_the_function`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py#L72)
- def [`test_picked_label_counts_asking_back_by_the_chosen_function`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py#L90)
- def [`test_negative_file_format`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py#L98)
- def [`test_negative_summary_counts_false_positives_to_the_trigger`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_eval_router.py#L109)
