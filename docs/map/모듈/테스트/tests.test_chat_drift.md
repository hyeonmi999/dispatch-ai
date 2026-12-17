---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_chat_drift.py"
owners:
  - "오정훈"
features:
  - "F-25"
  - "R-3"
aliases:
  - "test_chat_drift.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-25"
  - "feature/R-3"
  - "owner/오정훈"
---

# tests.test_chat_drift

> [!info] 이 파일 한눈에
> **하는 일** — 챗봇에서 예측 오차 점검·재학습 권고 묻기 (오정훈, 계획서 oh-evaluation.md Task E-11, 요청 R-3의 챗봇 쪽)
> **어느 기능의 일부인가** — [[F-25 배차 상담 챗봇]] (오정훈) · [[R-3 모델 점검·재학습 권고]] (박성훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[오정훈]], [[박성훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [tests/test_chat_drift.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py) (199줄)
- 계층: [[테스트]]
- 기능: [[F-25 배차 상담 챗봇]] · [[R-3 모델 점검·재학습 권고]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fchat_5fdrift["tests.test_chat_drift"]:::me
    n_tests_2etest_5fchat_5fdrift --> n_app_2eapi_2eroutes["api.routes"]:::api
    n_tests_2etest_5fchat_5fdrift --> n_app_2ecore_2eagent["core.agent"]:::code
    n_tests_2etest_5fchat_5fdrift --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_tests_2etest_5fchat_5fdrift --> n_app_2edb_2edatabase["db.database"]:::db
    n_tests_2etest_5fchat_5fdrift --> n_app_2edomains_2ebus_2edrift["bus.drift"]:::code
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

- `POST /api/{domain}/chat` → [[app.api.routes]] [`chat`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L148)

## 의존

- 이 파일이 쓰는 것: [[app.api.routes]] · [[app.config]] · [[app.core.agent]] · [[app.core.registry]] · [[app.db.database]] · [[app.domains.bus.drift]]

## 테스트 함수 (13개)

- `test_drift_questions_are_told_apart`
- `test_no_check_yet_says_so`
- `test_ok_week_reads_the_latest_check_and_does_not_decide`
- `test_retrain_week_gives_reasons_and_steps`
- `test_chat_api_returns_drift_tool`
- `test_staff_decision_is_read_and_shown`
- `test_multiline_note_stays_on_one_line`
- `test_retrain_without_decision_says_not_decided_yet`
- `test_ok_week_without_decision_adds_nothing`
- `test_unknown_decision_keeps_old_answer`
- `test_chat_api_reads_decision_from_db`
- `test_missing_reference_mae_skips_ratio_line`
- `test_soft_drift_words_need_no_route`

## 쓰는 설정값

`DRIFT_RETRAIN_STEPS` — [[설정값 보기]]

## 주요 정의

- def [`bus`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L19)
- def [`test_drift_questions_are_told_apart`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L57)
- def [`test_no_check_yet_says_so`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L61)
- def [`test_ok_week_reads_the_latest_check_and_does_not_decide`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L68)
- def [`test_retrain_week_gives_reasons_and_steps`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L80)
- def [`test_chat_api_returns_drift_tool`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L93)
- def [`test_staff_decision_is_read_and_shown`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L111)
- def [`test_multiline_note_stays_on_one_line`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L128)
- def [`test_retrain_without_decision_says_not_decided_yet`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L135)
- def [`test_ok_week_without_decision_adds_nothing`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L141)
- def [`test_unknown_decision_keeps_old_answer`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L149)
- def [`test_chat_api_reads_decision_from_db`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L160)
- def [`test_missing_reference_mae_skips_ratio_line`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L181)
- def [`test_soft_drift_words_need_no_route`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_chat_drift.py#L197)
- 그 밖에 내부 함수(`_`로 시작) 4개
