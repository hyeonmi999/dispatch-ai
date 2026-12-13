---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_chat_note.py"
owners:
  - "오정훈"
features:
  - "F-25"
aliases:
  - "test_chat_note.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-25"
  - "owner/오정훈"
---

# tests.test_chat_note

> [!info] 이 파일 한눈에
> **하는 일** — 챗봇 LLM 덧붙임 한 줄 (오정훈, 이슈 #21의 근본책)
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_chat_note.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_note.py) (121줄)
- 계층: [[테스트]]
- 기능: [[F-25 배차 상담 챗봇]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fchat_5fnote["tests.test_chat_note"]:::me
    n_tests_2etest_5fchat_5fnote --> n_app_2ecore_2eagent["core.agent"]:::code
    n_tests_2etest_5fchat_5fnote --> n_tests_2etest_5fguide["tests.test_guide"]:::code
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

- 이 파일이 쓰는 것: [[app.core.agent]] · [[tests.test_guide]]

## 테스트 함수 (6개)

- `test_note_is_off_by_default_even_with_use_llm`
- `test_plain_check_note_is_accepted`
- `test_note_with_numbers_or_judgement_is_rejected`
- `test_answer_keeps_template_and_appends_note`
- `test_rejected_note_leaves_template_only`
- `test_prompt_does_not_ask_for_a_rewrite`

## 주요 정의

- def [`sample_model`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_note.py#L21)
- def [`note_on`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_note.py#L27)
- def [`test_note_is_off_by_default_even_with_use_llm`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_note.py#L32)
- def [`test_plain_check_note_is_accepted`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_note.py#L47)
- def [`test_note_with_numbers_or_judgement_is_rejected`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_note.py#L81)
- def [`test_answer_keeps_template_and_appends_note`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_note.py#L89)
- def [`test_rejected_note_leaves_template_only`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_note.py#L104)
- def [`test_prompt_does_not_ask_for_a_rewrite`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_note.py#L111)
- 그 밖에 내부 함수(`_`로 시작) 1개
