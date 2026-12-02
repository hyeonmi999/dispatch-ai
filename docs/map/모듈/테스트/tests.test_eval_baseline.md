---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_eval_baseline.py"
owners:
  - "오정훈"
aliases:
  - "test_eval_baseline.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "owner/오정훈"
---

# tests.test_eval_baseline

> [!info] 이 파일 한눈에
> **하는 일** — 기준선 비교 채점기 (오정훈, 계획서 oh-evaluation.md Task E-13)
> **어느 기능의 일부인가** — 기능 목록에 직접 걸린 기능 없음 (여러 기능이 함께 쓰는 공용 파일)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_eval_baseline.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_baseline.py) (106줄)
- 계층: [[테스트]]
- 기능: —
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5feval_5fbaseline["tests.test_eval_baseline"]:::me
    n_tests_2etest_5feval_5fbaseline --> n_scripts_2eeval_5fbaseline["eval_baseline"]:::code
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

- 이 파일이 쓰는 것: [[scripts.eval_baseline]]

## 테스트 함수 (7개)

- `test_keys_are_values_with_units_times_and_decimals`
- `test_same_value_is_correct_and_a_made_up_value_is_invented`
- `test_no_value_is_no_answer_and_question_values_do_not_count`
- `test_out_of_scope_and_clarify`
- `test_guide_route_is_checked_against_the_network_not_the_service_answer`
- `test_walk_only_expects_walking`
- `test_routes_and_prompt`

## 주요 정의

- def [`sample_model`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_baseline.py#L14)
- def [`test_keys_are_values_with_units_times_and_decimals`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_baseline.py#L40)
- def [`test_same_value_is_correct_and_a_made_up_value_is_invented`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_baseline.py#L46)
- def [`test_no_value_is_no_answer_and_question_values_do_not_count`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_baseline.py#L55)
- def [`test_out_of_scope_and_clarify`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_baseline.py#L68)
- def [`test_guide_route_is_checked_against_the_network_not_the_service_answer`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_baseline.py#L79)
- def [`test_walk_only_expects_walking`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_baseline.py#L91)
- def [`test_routes_and_prompt`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_baseline.py#L99)
- 그 밖에 내부 함수(`_`로 시작) 1개
