---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/guide.py"
owners:
  - "오정훈"
  - "박성훈"
features:
  - "F-28"
aliases:
  - "guide.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/F-28"
  - "owner/오정훈"
  - "owner/박성훈"
---

# app.domains.bus.guide

> [!info] 이 파일 한눈에
> **하는 일** — 길안내: 정류장 후보 → 직행·환승 한 번 → 구간 시간·혼잡도 → 추천
> **어느 기능의 일부인가** — [[F-28 버스 길안내 (챗봇)]] (오정훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]], [[박성훈]]

- 원문: [app/domains/bus/guide.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py) (745줄)
- 계층: [[도메인 계층]]
- 기능: [[F-28 버스 길안내 (챗봇)]]
- 고친 사람 (커밋 많은 순): [[오정훈]], [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2eguide["bus.guide"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2eguide
    n_scripts_2eeval_5fbaseline["eval_baseline"]:::code --> n_app_2edomains_2ebus_2eguide
    n_scripts_2eeval_5fguide_5fbaseline["eval_guide_baseline"]:::code --> n_app_2edomains_2ebus_2eguide
    n_app_2edomains_2ebus_2eguide --> n_app_2edomains_2ebus_2eadvisor["bus.advisor"]:::code
    tests_n["테스트 3개가 import"]:::more -.-> n_app_2edomains_2ebus_2eguide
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.advisor]]
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[scripts.eval_baseline]] · [[scripts.eval_guide_baseline]]

## 이 파일을 import하는 테스트

[[tests.test_guide]] · [[tests.test_guide_walk]] · [[tests.test_review_fixes]]

## 쓰는 설정값

`BUS_CAPACITY` · `GUIDE_CANDIDATES` · `GUIDE_CLOCK_MINUTE` · `GUIDE_CROWD_MIN_GAP` · `GUIDE_CROWD_TRADEOFF_MIN` · `GUIDE_DEFAULT_KMH` · `GUIDE_DEFAULT_MIN_PER_STOP` · `GUIDE_DIRECTION_MIN_M` · `GUIDE_EARLY_HOUR` · `GUIDE_FIRST_BUS_WAIT_MAX_MIN` · `GUIDE_MAX_OPTIONS` · `GUIDE_NEAR_STOPS` · `GUIDE_PEAK_FACTOR` · `GUIDE_PEAK_HOURS` · `GUIDE_PLACE_M` · `GUIDE_PLACE_TRIES` · `GUIDE_SAME_PLACE_M` · `GUIDE_SCAN_FACTOR` · `GUIDE_SHORT_LEG_MIN` · `GUIDE_SPEED_RANGE_KMH` · `GUIDE_TRANSFER_M` · `GUIDE_WALK_M` · `GUIDE_WALK_M_PER_MIN` · `INTERIM_DIR` — [[설정값 보기]]

## 주요 정의

- class [`GuideError`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L71)
- def [`distance_m`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L75)
- def [`direction_of`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L85)
- def [`walk_minutes`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L94)
- class [`BusGuide`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L131)
    - [_load_network](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L144) · [_build](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L152) · [_build_index](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L159) · [_cell](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L208) · [near_stations](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L211) · [last_seq](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L229) · [_timetable_speed](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L236) · [ride_minutes](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L249) · [search](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L282) · [by_name](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L293) · [places](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L318) · [gap_m](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L333) · [around](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L337) · [near](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L358) · [_candidates](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L379) · [minutes_from_start](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L423) · [first_bus_arrival](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L430) · [last_bus_arrival](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L439) · [_day](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L451) · [_leg](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L459) · [_legs](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L556) · [_walk_directions](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L568) · [basis](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L580) · [assumption](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L609) · [_plan](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L616) · [find](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/guide.py#L671)
- 그 밖에 내부 함수(`_`로 시작) 5개

## 이 파일이 나오는 곳

- 요청 흐름: [[요청 흐름 보기#버스 길안내|버스 길안내]]
