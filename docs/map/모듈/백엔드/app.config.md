---
generated: dispatch-ai-vault
kind: "모듈"
layer: "설정"
source: "app/config.py"
owners:
  - "오정훈"
  - "박성훈"
  - "김주혜"
features:
  - "F-00"
aliases:
  - "config.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/설정"
  - "feature/F-00"
  - "owner/오정훈"
  - "owner/박성훈"
---

# app.config

> [!info] 이 파일 한눈에
> **하는 일** — 경로·모델명·임계값 설정 한 곳 (.env로 덮어씀)
> **어느 기능의 일부인가** — [[F-00 공통 플랫폼·도메인 확장]] (초기 구현(공통))
> **어디에 있나** — [[설정]]: 경로·모델명·임계값을 한 곳에 (.env로 덮어씀). 코드 중간에 숫자를 쓰지 않는 룰의 근거
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[오정훈]], [[박성훈]], [[김주혜]]

- 원문: [app/config.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/config.py) (317줄)
- 계층: [[설정]]
- 기능: [[F-00 공통 플랫폼·도메인 확장]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[박성훈]], [[김주혜]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2econfig["config"]:::me
    n_app_2eapi_2eroutes["api.routes"]:::api --> n_app_2econfig
    n_app_2ecore_2eagent["core.agent"]:::code --> n_app_2econfig
    n_app_2ecore_2edocuments["core.documents"]:::code --> n_app_2econfig
    n_app_2ecore_2edomain["core.domain"]:::code --> n_app_2econfig
    n_app_2ecore_2ellm["core.llm"]:::code --> n_app_2econfig
    n_app_2ecore_2eprompts["core.prompts"]:::code --> n_app_2econfig
    n_app_2ecore_2erag["core.rag"]:::code --> n_app_2econfig
    n_app_2ecore_2eschemas["core.schemas"]:::code --> n_app_2econfig
    n_app_2edb_2edatabase["db.database"]:::db --> n_app_2econfig
    n_app_2edb_2erepository["db.repository"]:::db --> n_app_2econfig
    more_u["… 외 42개"]:::more --> n_app_2econfig
    tests_n["테스트 12개가 import"]:::more -.-> n_app_2econfig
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

- 이 파일을 쓰는 것: [[app.api.routes]] · [[app.core.agent]] · [[app.core.documents]] · [[app.core.domain]] · [[app.core.llm]] · [[app.core.prompts]] · [[app.core.rag]] · [[app.core.schemas]] · [[app.db.database]] · [[app.db.repository]] · [[app.domains.bus.adapter]] · [[app.domains.bus.advisor]] · [[app.domains.bus.backtest]] · [[app.domains.bus.calibration]] · [[app.domains.bus.data]] · [[app.domains.bus.drift]] · [[app.domains.bus.features]] · [[app.domains.bus.forecaster]] · [[app.domains.bus.guide]] · [[app.domains.bus.optimizer]] · [[app.domains.bus.review_history]] · [[app.domains.bus.runtime]] · [[app.domains.bus.schemas]] · [[app.domains.bus.topis]] · [[app.domains.bus.traffic]] · [[scripts.backtest]] · [[scripts.build_index]] · [[scripts.build_lora_data]] · [[scripts.build_runtime_table]] · [[scripts.build_topis_links]] · [[scripts.build_topis_speed]] · [[scripts.calibrate_p90]] · [[scripts.check_drift]] · [[scripts.compare_guide_time_basis]] · [[scripts.compare_runtime]] · [[scripts.eval_baseline]] · [[scripts.eval_chat_note]] · [[scripts.eval_document_access]] · [[scripts.eval_guide_baseline]] · [[scripts.eval_rag]] · [[scripts.eval_router]] · [[scripts.experiment_retrieval]] · [[scripts.experiment_short_lag]] · [[scripts.explain_prediction_error]] · [[scripts.export_chat_feedback]] · [[scripts.fetch_network_stops]] · [[scripts.fetch_route_geo]] · [[scripts.fetch_weather]] · [[scripts.finetune_lora]] · [[scripts.fleet_margin]] · [[scripts.make_sample_data]] · [[scripts.record_topis]]

## 이 파일을 import하는 테스트

[[tests.test_api]] · [[tests.test_backtest]] · [[tests.test_bus_documents]] · [[tests.test_calibration]] · [[tests.test_chat_drift]] · [[tests.test_forecast]] · [[tests.test_guide_walk]] · [[tests.test_optimize]] · [[tests.test_review_history]] · [[tests.test_route_info_runtime]] · [[tests.test_runtime]] · [[tests.test_traffic]]

## 주요 정의

- def [`resolve_data_mode`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/config.py#L127)
