---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/advisor.py"
owners:
  - "박성훈"
features:
  - "F-03"
  - "F-04"
aliases:
  - "advisor.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-03"
  - "feature/F-04"
  - "owner/박성훈"
---

# app.domains.bus.advisor

> [!info] 이 파일 한눈에
> **하는 일** — 혼잡도 계산(기점 출발 시각 기준)과 증차·감차·유지 권고 규칙
> **어느 기능의 일부인가** — [[F-03 구간별 혼잡도 계산]] (초기 구현(공통)) · [[F-04 규칙 기반 배차 권고]] (초기 구현(공통))
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/advisor.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py) (412줄)
- 계층: [[도메인 계층]]
- 기능: [[F-03 구간별 혼잡도 계산]] · [[F-04 규칙 기반 배차 권고]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2eadvisor
    n_app_2edomains_2ebus_2ebacktest["bus.backtest"]:::code --> n_app_2edomains_2ebus_2eadvisor
    n_app_2edomains_2ebus_2eguide["bus.guide"]:::code --> n_app_2edomains_2ebus_2eadvisor
    n_app_2edomains_2ebus_2eoptimizer["bus.optimizer"]:::code --> n_app_2edomains_2ebus_2eadvisor
    n_app_2edomains_2ebus_2esimulator["bus.simulator"]:::code --> n_app_2edomains_2ebus_2eadvisor
    n_scripts_2ebacktest["backtest"]:::code --> n_app_2edomains_2ebus_2eadvisor
    n_scripts_2eeval_5fguide_5fbaseline["eval_guide_baseline"]:::code --> n_app_2edomains_2ebus_2eadvisor
    n_scripts_2eeval_5frewrite_5fguard["eval_rewrite_guard"]:::code --> n_app_2edomains_2ebus_2eadvisor
    n_scripts_2eexplain_5fprediction_5ferror["explain_prediction_error"]:::code --> n_app_2edomains_2ebus_2eadvisor
    n_app_2edomains_2ebus_2eadvisor --> n_app_2ecore_2eadvisor["core.advisor"]:::code
    n_app_2edomains_2ebus_2eadvisor --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_app_2edomains_2ebus_2eadvisor --> n_app_2edomains_2ebus_2efleet["bus.fleet"]:::code
    n_app_2edomains_2ebus_2eadvisor --> n_app_2edomains_2ebus_2eforecaster["bus.forecaster"]:::code
    tests_n["테스트 3개가 import"]:::more -.-> n_app_2edomains_2ebus_2eadvisor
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.core.advisor]] · [[app.domains.bus.data]] · [[app.domains.bus.fleet]] · [[app.domains.bus.forecaster]]
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[app.domains.bus.backtest]] · [[app.domains.bus.guide]] · [[app.domains.bus.optimizer]] · [[app.domains.bus.simulator]] · [[scripts.backtest]] · [[scripts.eval_guide_baseline]] · [[scripts.eval_rewrite_guard]] · [[scripts.explain_prediction_error]]

## 이 파일을 import하는 테스트

[[tests.test_backtest]] · [[tests.test_forecast]] · [[tests.test_review_fixes]]

## 쓰는 설정값

`BUS_CAPACITY` · `BUS_DEPARTURE_STOPS` · `CONGESTION_HIGH` · `CONGESTION_LEVELS` · `CONGESTION_LOW` · `CONGESTION_TARGET` — [[설정값 보기]]

## 주요 정의

- def [`congestion_level`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L54)
- def [`departures`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L63)
- def [`departures_by_hour`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L69)
- class [`BusAdvisor`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L79)
    - [clear_cache](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L87) · [stop_names](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L90) · [analyze_day](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L100) · [departure_hour](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L155) · [departure_minute](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L166) · [hour_state](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L180) · [analyze_hour](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L203) · [advise](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L329) · [advise_all](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L345) · [overview](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/advisor.py#L382)
- 그 밖에 내부 함수(`_`로 시작) 1개

## 이 파일이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#배차 권고|배차 권고]]
- 요청 흐름: [[요청 흐름 보기#버스 길안내|버스 길안내]]
- 요청 흐름: [[요청 흐름 보기#배차간격 시뮬레이션|배차간격 시뮬레이션]]
