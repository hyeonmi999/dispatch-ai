---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_eval_agent_format.py"
owners:
  - "김주혜"
features:
  - "F-33"
aliases:
  - "test_eval_agent_format.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-33"
  - "owner/김주혜"
---

# tests.test_eval_agent_format

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[F-33 챗봇 채점 문제집]] (김주혜)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[김주혜]] · 커밋으로 고친 사람 [[김주혜]]

- 원문: [tests/test_eval_agent_format.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py) (112줄)
- 계층: [[테스트]]
- 기능: [[F-33 챗봇 채점 문제집]]
- 고친 사람 (커밋 많은 순): [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5feval_5fagent_5fformat["tests.test_eval_agent_format"]:::me
    n_tests_2etest_5feval_5fagent_5fformat --> n_scripts_2eeval_5fagent["eval_agent"]:::code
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

- 이 파일이 쓰는 것: [[scripts.eval_agent]]

## 테스트 함수 (13개)

- `test_requested_tools_are_graded`
- `test_none_requires_out_of_scope_not_clarification`
- `test_legacy_format_stays_compatible`
- `test_conflicting_fields_are_rejected`
- `test_must_groups_and_forbid_are_graded`
- `test_invalid_requested_tools_are_rejected`
- `test_missing_tools_field_is_not_silently_treated_as_out_of_scope`
- `test_check_only_does_not_start_adapter`
- `test_previous_saved_legacy_result_is_reproduced`
- `test_duplicate_ids_are_rejected`
- `test_malformed_intent_raises_validation_error`
- `test_current_dataset_rejects_right_tool_with_wrong_route_or_hour`
- `test_current_dataset_checks_simulation_interval`

## 주요 정의

- def [`sample_model`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L6)
- def [`result`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L10)
- def [`test_requested_tools_are_graded`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L15)
- def [`test_none_requires_out_of_scope_not_clarification`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L19)
- def [`test_legacy_format_stays_compatible`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L25)
- def [`test_conflicting_fields_are_rejected`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L31)
- def [`test_must_groups_and_forbid_are_graded`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L36)
- def [`test_invalid_requested_tools_are_rejected`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L44)
- def [`test_missing_tools_field_is_not_silently_treated_as_out_of_scope`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L49)
- def [`test_check_only_does_not_start_adapter`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L54)
- def [`test_previous_saved_legacy_result_is_reproduced`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L64)
- def [`test_duplicate_ids_are_rejected`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L76)
- def [`test_malformed_intent_raises_validation_error`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L83)
- def [`test_current_dataset_rejects_right_tool_with_wrong_route_or_hour`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L89)
- def [`test_current_dataset_checks_simulation_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_eval_agent_format.py#L104)
