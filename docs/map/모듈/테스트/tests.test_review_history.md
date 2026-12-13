---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_review_history.py"
owners:
  - "박성훈"
features:
  - "F-02"
  - "F-04"
  - "F-07"
aliases:
  - "test_review_history.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-02"
  - "feature/F-04"
  - "feature/F-07"
  - "owner/박성훈"
---

# tests.test_review_history

> [!info] 이 파일 한눈에
> **하는 일** — 지난 검토 이력 → 다음 권고 (app/domains/bus/review_history.py, 제출 점검표 #9)
> **어느 기능의 일부인가** — [[F-02 승객 수 예측]] (초기 구현(공통)) · [[F-04 규칙 기반 배차 권고]] (초기 구현(공통)) · [[F-07 권고 검토·이력]] (초기 구현(공통))
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [tests/test_review_history.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_review_history.py) (183줄)
- 계층: [[테스트]]
- 기능: [[F-02 승객 수 예측]] · [[F-04 규칙 기반 배차 권고]] · [[F-07 권고 검토·이력]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5freview_5fhistory["tests.test_review_history"]:::me
    n_tests_2etest_5freview_5fhistory --> n_app_2ecore_2ehistory["core.history"]:::code
    n_tests_2etest_5freview_5fhistory --> n_app_2ecore_2eregistry["core.registry"]:::code
    n_tests_2etest_5freview_5fhistory --> n_app_2edb_2edatabase["db.database"]:::db
    n_tests_2etest_5freview_5fhistory --> n_app_2edb_2erepository["db.repository"]:::db
    n_tests_2etest_5freview_5fhistory --> n_app_2edomains_2ebus_2efeatures["bus.features"]:::code
    n_tests_2etest_5freview_5fhistory --> n_app_2edomains_2ebus_2ereview_5fhistory["bus.review_history"]:::code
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

- `GET /api/bus/meta` → [[app.domains.bus.adapter]] [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L477)
- `POST /api/{domain}/advise` → [[app.api.routes]] [`advise`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L126)

## 의존

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.history]] · [[app.core.registry]] · [[app.db.database]] · [[app.db.repository]] · [[app.domains.bus.features]] · [[app.domains.bus.review_history]]

## 테스트 함수 (8개)

- `test_counts_hindsight_and_reason`
- `test_empty_history_has_no_notes`
- `test_same_date_counts_once_latest_review_wins`
- `test_items_are_capped`
- `test_adapter_keeps_same_daytype_and_attaches_actual`
- `test_adapter_filters_daytype_before_cutting`
- `test_past_reviews_query_filters_until_date_and_reads_enough`
- `test_review_history_failure_does_not_block_advise`

## 쓰는 설정값

`LIST_LIMIT_MAX` · `PAST_REVIEW_LIMIT` — [[설정값 보기]]

## 주요 정의

- def [`test_counts_hindsight_and_reason`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_review_history.py#L15)
- def [`test_empty_history_has_no_notes`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_review_history.py#L33)
- def [`test_same_date_counts_once_latest_review_wins`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_review_history.py#L38)
- def [`test_items_are_capped`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_review_history.py#L46)
- def [`test_adapter_keeps_same_daytype_and_attaches_actual`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_review_history.py#L51)
- def [`test_adapter_filters_daytype_before_cutting`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_review_history.py#L76)
- def [`test_past_reviews_query_filters_until_date_and_reads_enough`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_review_history.py#L121)
- def [`test_review_history_failure_does_not_block_advise`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_review_history.py#L159)
- 그 밖에 내부 함수(`_`로 시작) 1개
