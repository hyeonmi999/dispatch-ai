---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_chat_feedback.py"
owners:
  - "오정훈"
features:
  - "E-6"
aliases:
  - "test_chat_feedback.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/E-6"
  - "owner/오정훈"
---

# tests.test_chat_feedback

> [!info] 이 파일 한눈에
> **하는 일** — 챗봇 답변 평가 (오정훈, 계획서 oh-evaluation.md Task E-6)
> **어느 기능의 일부인가** — [[E-6 챗봇 답변 평가]] (오정훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_chat_feedback.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_feedback.py) (80줄)
- 계층: [[테스트]]
- 기능: [[E-6 챗봇 답변 평가]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fchat_5ffeedback["tests.test_chat_feedback"]:::me
    n_tests_2etest_5fchat_5ffeedback --> n_app_2edb_2erepository["db.repository"]:::db
    n_tests_2etest_5fchat_5ffeedback --> n_scripts_2eexport_5fchat_5ffeedback["export_chat_feedback"]:::code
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

## 부르는 API

- `GET /api/{domain}/chat/feedback` → [[app.api.routes]] [`chat_feedback_list`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L162)
- `POST /api/{domain}/chat/{chat_id}/feedback` → [[app.api.routes]] [`chat_feedback`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L146)

## 의존

- 이 파일이 쓰는 것: [[app.db.repository]] · [[scripts.export_chat_feedback]]

## 테스트 함수 (6개)

- `test_feedback_is_saved_and_can_be_changed`
- `test_feedback_for_unknown_chat_is_404`
- `test_feedback_request_must_say_helpful_or_not`
- `test_feedback_without_db_is_503`
- `test_feedback_list_passes_filter`
- `test_unhelpful_answers_become_question_candidates`

## 주요 정의

- def [`saved`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_feedback.py#L13)
- def [`test_feedback_is_saved_and_can_be_changed`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_feedback.py#L27)
- def [`test_feedback_for_unknown_chat_is_404`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_feedback.py#L34)
- def [`test_feedback_request_must_say_helpful_or_not`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_feedback.py#L39)
- def [`test_feedback_without_db_is_503`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_feedback.py#L45)
- def [`test_feedback_list_passes_filter`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_feedback.py#L54)
- def [`test_unhelpful_answers_become_question_candidates`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_chat_feedback.py#L68)
