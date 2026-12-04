---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_drift.py"
owners:
  - "박성훈"
features:
  - "R-3"
aliases:
  - "test_drift.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/R-3"
  - "owner/박성훈"
---

# tests.test_drift

> [!info] 이 파일 한눈에
> **하는 일** — (설명 없음)
> **어느 기능의 일부인가** — [[R-3 모델 점검·재학습 권고]] (박성훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [tests/test_drift.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py) (122줄)
- 계층: [[테스트]]
- 기능: [[R-3 모델 점검·재학습 권고]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fdrift["tests.test_drift"]:::me
    n_tests_2etest_5fdrift --> n_app_2edb_2erepository["db.repository"]:::db
    n_tests_2etest_5fdrift --> n_app_2edomains_2ebus_2edrift["bus.drift"]:::code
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

- `GET /api/bus/drift` → [[app.domains.bus.adapter]] [`drift_checks`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L450)
- `POST /api/bus/drift/{check_id}/review` → [[app.domains.bus.adapter]] [`review_drift`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L462)

## 의존

- 이 파일이 쓰는 것: [[app.db.repository]] · [[app.domains.bus.drift]]

## 테스트 함수 (10개)

- `test_judge_passes_when_error_is_like_evaluation`
- `test_judge_recommends_retrain_when_error_grows`
- `test_judge_recommends_when_worse_than_last_year`
- `test_judge_recommends_when_upper_misses_actual`
- `test_judge_holds_when_too_few_days_and_skips_p90_without_table`
- `test_weeks_are_monday_to_sunday`
- `test_check_files_round_trip_and_reject_odd_ids`
- `test_drift_list_api`
- `test_drift_review_api_without_db_and_unknown_id`
- `test_drift_review_api_saves_decision`

## 주요 정의

- def [`test_judge_passes_when_error_is_like_evaluation`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py#L24)
- def [`test_judge_recommends_retrain_when_error_grows`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py#L34)
- def [`test_judge_recommends_when_worse_than_last_year`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py#L42)
- def [`test_judge_recommends_when_upper_misses_actual`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py#L48)
- def [`test_judge_holds_when_too_few_days_and_skips_p90_without_table`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py#L55)
- def [`test_weeks_are_monday_to_sunday`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py#L63)
- def [`test_check_files_round_trip_and_reject_odd_ids`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py#L69)
- def [`saved`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py#L86)
- def [`test_drift_list_api`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py#L93)
- def [`test_drift_review_api_without_db_and_unknown_id`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py#L102)
- def [`test_drift_review_api_saves_decision`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/tests/test_drift.py#L109)
- 그 밖에 내부 함수(`_`로 시작) 1개
