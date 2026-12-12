---
generated: dispatch-ai-vault
kind: "모듈"
layer: "테스트"
source: "tests/test_audit_fixes.py"
owners:
  - "박성훈"
features:
  - "F-02"
  - "F-03"
  - "F-04"
  - "F-07"
  - "F-12"
  - "F-13"
aliases:
  - "test_audit_fixes.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/테스트"
  - "feature/F-02"
  - "feature/F-03"
  - "feature/F-04"
  - "feature/F-07"
  - "feature/F-12"
  - "feature/F-13"
  - "owner/박성훈"
---

# tests.test_audit_fixes

> [!info] 이 파일 한눈에
> **하는 일** — 2026-12-04 전체 서비스 점검에서 나온 박성훈 몫 (b안 1~7) 재현 테스트
> **어느 기능의 일부인가** — [[F-02 승객 수 예측]] (초기 구현(공통)) · [[F-03 구간별 혼잡도 계산]] (초기 구현(공통)) · [[F-04 규칙 기반 배차 권고]] (초기 구현(공통)) · [[F-07 권고 검토·이력]] (초기 구현(공통)) · [[F-12 배차간격 변경 시뮬레이션]] (박성훈) · [[F-13 전 노선 배차 최적화 알고리즘]] (박성훈)
> **어디에 있나** — [[테스트]]: pytest. 합성 데이터로 LLM·외부 연결 없이 돎
> **누가 만들었나** — 기능 담당 초기 구현(공통), [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [tests/test_audit_fixes.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py) (144줄)
- 계층: [[테스트]]
- 기능: [[F-02 승객 수 예측]] · [[F-03 구간별 혼잡도 계산]] · [[F-04 규칙 기반 배차 권고]] · [[F-07 권고 검토·이력]] · [[F-12 배차간격 변경 시뮬레이션]] · [[F-13 전 노선 배차 최적화 알고리즘]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_tests_2etest_5faudit_5ffixes["tests.test_audit_fixes"]:::me
    n_tests_2etest_5faudit_5ffixes --> n_app_2edb_2edatabase["db.database"]:::db
    n_tests_2etest_5faudit_5ffixes --> n_app_2edb_2erepository["db.repository"]:::db
    n_tests_2etest_5faudit_5ffixes --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    n_tests_2etest_5faudit_5ffixes --> n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::code
    n_tests_2etest_5faudit_5ffixes --> n_app_2edomains_2ebus_2esimulator["bus.simulator"]:::code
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

- `GET /api/advisories` → [[app.api.routes]] [`advisories`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L186)
- `GET /api/advisories/batches` → [[app.api.routes]] [`advisory_batches`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L191)
- `GET /api/bus/meta` → [[app.domains.bus.adapter]] [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L477)
- `GET /api/bus/overview` → [[app.domains.bus.adapter]] [`overview`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L624)
- `GET /api/bus/routes/{route}/timeseries` → [[app.domains.bus.adapter]] [`timeseries`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L497)
- `POST /api/advisories/{advisory_id}/review` → [[app.api.routes]] [`review`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L216)
- `POST /api/bus/optimize` → [[app.domains.bus.adapter]] [`optimize_dispatch`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L570)
- `POST /api/bus/simulate` → [[app.domains.bus.adapter]] [`simulate_interval`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/adapter.py#L566)
- `POST /api/{domain}/advise` → [[app.api.routes]] [`advise`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/api/routes.py#L126)

## 의존

- 이 파일이 쓰는 것: [[app.db.database]] · [[app.db.repository]] · [[app.domains.bus.advisor]] · [[app.domains.bus.optimizer]] · [[app.domains.bus.simulator]]

## 테스트 함수 (13개)

- `test_history_limit_is_bounded`
- `test_history_limit_default_and_max_ok`
- `test_advise_bad_llm_option_is_422`
- `test_overview_out_of_range_is_422`
- `test_overview_in_range_still_lists_routes`
- `test_fmt_congestion_floors_like_screen`
- `test_advise_rationale_uses_same_congestion_text`
- `test_timeseries_hours_carry_same_runtime_as_simulator`
- `test_review_again_is_409_and_names_saved_decision`
- `test_first_review_and_missing_advisory`
- `test_repository_only_updates_pending_rows`
- `test_optimizer_buses_match_simulator_for_one_hour`
- `test_bus_count_has_one_definition`

## 주요 정의

- def [`meta`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L10)
- def [`test_history_limit_is_bounded`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L17)
- def [`test_history_limit_default_and_max_ok`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L24)
- def [`test_advise_bad_llm_option_is_422`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L31)
- def [`test_overview_out_of_range_is_422`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L40)
- def [`test_overview_in_range_still_lists_routes`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L48)
- def [`test_fmt_congestion_floors_like_screen`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L56)
- def [`test_advise_rationale_uses_same_congestion_text`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L60)
- def [`test_timeseries_hours_carry_same_runtime_as_simulator`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L71)
- def [`test_review_again_is_409_and_names_saved_decision`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L98)
- def [`test_first_review_and_missing_advisory`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L105)
- def [`test_repository_only_updates_pending_rows`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L112)
- def [`test_optimizer_buses_match_simulator_for_one_hour`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L124)
- def [`test_bus_count_has_one_definition`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/tests/test_audit_fixes.py#L136)
- 그 밖에 내부 함수(`_`로 시작) 1개
