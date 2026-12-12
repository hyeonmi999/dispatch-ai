---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/traffic.py"
owners:
  - "박성훈"
features:
  - "P-9"
aliases:
  - "traffic.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/P-9"
  - "owner/박성훈"
---

# app.domains.bus.traffic

> [!info] 이 파일 한눈에
> **하는 일** — 실시간 사고·정체 알림: 노선 경로 근처 돌발 + 평소보다 늘어난 한 바퀴 시간. 배차 값은 안 바꿈 (P-9)
> **어느 기능의 일부인가** — [[P-9 실시간 사고·정체 알림]] (박성훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/traffic.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py) (524줄)
- 계층: [[도메인 계층]]
- 기능: [[P-9 실시간 사고·정체 알림]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2etraffic["bus.traffic"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2etraffic
    n_scripts_2ebuild_5ftopis_5flinks["build_topis_links"]:::code --> n_app_2edomains_2ebus_2etraffic
    n_scripts_2erecord_5ftopis["record_topis"]:::code --> n_app_2edomains_2ebus_2etraffic
    n_app_2edomains_2ebus_2etraffic --> n_app_2edomains_2ebus_2efeatures["bus.features"]:::code
    n_app_2edomains_2ebus_2etraffic --> n_app_2edomains_2ebus_2efleet["bus.fleet"]:::code
    n_app_2edomains_2ebus_2etraffic --> n_app_2edomains_2ebus_2etopis["bus.topis"]:::code
    tests_n["테스트 1개가 import"]:::more -.-> n_app_2edomains_2ebus_2etraffic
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.features]] · [[app.domains.bus.fleet]] · [[app.domains.bus.topis]]
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[scripts.build_topis_links]] · [[scripts.record_topis]]

## 이 파일을 import하는 테스트

[[tests.test_traffic]]

## 쓰는 설정값

`TOPIS_ACC_NEAR_M` · `TOPIS_BAND_TIERS` · `TOPIS_CACHE_SECONDS` · `TOPIS_EXTRA_WARN_RATIO` · `TOPIS_FETCH_DEADLINE` · `TOPIS_LINK_MAX_ANGLE` · `TOPIS_LINK_NEAR_M` · `TOPIS_LINK_SPEED` · `TOPIS_LONG_TERM_DAYS` · `TOPIS_MAX_CONCURRENCY` · `TOPIS_MIN_COVERAGE` · `TOPIS_ROUTE_LINKS` · `TOPIS_ROUTE_SEGMENTS` · `TOPIS_SEGMENT_MIN_M` · `TOPIS_SLOW_LINKS_TOP` · `TOPIS_SLOW_RATIO` · `TOPIS_SNAPSHOT_DIR` — [[설정값 보기]]

## 주요 정의

- def [`path_xy`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L51)
- def [`distance_to_path`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L56)
- def [`nearest_stop`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L73)
- def [`clean_incidents`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L103)
- def [`is_active`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L136)
- def [`is_overdue`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L143)
- def [`is_long_term`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L149)
- def [`route_incidents`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L154)
- def [`extra_minutes`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L179)
- def [`assign_segments`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L204)
- def [`segment_speeds`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L238)
- def [`slow_links`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L256)
- def [`delayed_run`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L275)
- def [`fleet_check`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L285)
- def [`is_slow`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L295)
- def [`messages_for`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L301)
- class [`TrafficAlerts`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L320)
    - [snapshot_dir](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L339) · [_read](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L344) · [route_links](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L355) · [route_segments](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L362) · [link_speed](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L369) · [ready](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L375) · [_route_xy](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L381) · [codes](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L388) · [fetch](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L399) · [build](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L441) · [live](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L486) · [replay](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L503)
- def [`criteria`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L514)
- def [`plan_from`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/traffic.py#L520)
- 그 밖에 내부 함수(`_`로 시작) 2개
