---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_model_versions.py"
owners:
  - "박성훈"
features:
  - "R-3"
aliases:
  - "test_model_versions.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/R-3"
  - "owner/박성훈"
---

# tests.test_model_versions

> [!info] 이 파일 한눈에
> **하는 일** — 직전 모델 보존·비교·되돌리기 (app/domains/bus/model_versions.py, 제출 점검표 #22)
> **어느 기능의 일부인가** — [[R-3 모델 점검·재학습 권고]] (박성훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [tests/test_model_versions.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_model_versions.py) (91줄)
- 계층: [[테스트]]
- 기능: [[R-3 모델 점검·재학습 권고]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5fmodel_5fversions["tests.test_model_versions"]:::me
    n_tests_2etest_5fmodel_5fversions --> n_app_2edomains_2ebus_2emodel_5fversions["bus.model_versions"]:::code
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

- 이 파일이 쓰는 것: [[app.domains.bus.model_versions]]

## 테스트 함수 (6개)

- `test_archive_keeps_only_the_latest_previous`
- `test_rollback_swaps_and_twice_restores`
- `test_rollback_without_previous_fails`
- `test_error_summary_mae_and_wape`
- `test_compare_splits_earlier_and_new_dates_and_judges_on_new`
- `test_verdict_falls_back_to_earlier_dates_and_tolerates_tiny_noise`

## 주요 정의

- def [`test_archive_keeps_only_the_latest_previous`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_model_versions.py#L21)
- def [`test_rollback_swaps_and_twice_restores`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_model_versions.py#L34)
- def [`test_rollback_without_previous_fails`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_model_versions.py#L52)
- def [`test_error_summary_mae_and_wape`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_model_versions.py#L59)
- def [`test_compare_splits_earlier_and_new_dates_and_judges_on_new`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_model_versions.py#L77)
- def [`test_verdict_falls_back_to_earlier_dates_and_tolerates_tiny_noise`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_model_versions.py#L86)
- 그 밖에 내부 함수(`_`로 시작) 2개
