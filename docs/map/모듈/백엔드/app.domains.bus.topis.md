---
generated: dispatch-ai-vault
kind: "모듈"
layer: "도메인 계층"
source: "app/domains/bus/topis.py"
owners:
  - "박성훈"
features:
  - "P-9"
aliases:
  - "topis.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/도메인"
  - "feature/P-9"
  - "owner/박성훈"
---

# app.domains.bus.topis

> [!info] 이 파일 한눈에
> **하는 일** — 서울 TOPIS 실시간 돌발·링크 속도 받기 (XML, 좌표 EPSG:5181 변환) (P-9)
> **어느 기능의 일부인가** — [[P-9 실시간 사고·정체 알림]] (박성훈)
> **어디에 있나** — [[도메인 계층]]: 도메인별 계산. bus만 구현되어 있고 logistics·field_service는 501
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [app/domains/bus/topis.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py) (220줄)
- 계층: [[도메인 계층]]
- 기능: [[P-9 실시간 사고·정체 알림]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_app_2edomains_2ebus_2etopis["bus.topis"]:::me
    n_app_2edomains_2ebus_2eadapter["bus.adapter"]:::code --> n_app_2edomains_2ebus_2etopis
    n_app_2edomains_2ebus_2etraffic["bus.traffic"]:::code --> n_app_2edomains_2ebus_2etopis
    n_scripts_2ebuild_5ftopis_5flinks["build_topis_links"]:::code --> n_app_2edomains_2ebus_2etopis
    n_scripts_2erecord_5ftopis["record_topis"]:::code --> n_app_2edomains_2ebus_2etopis
    tests_n["테스트 2개가 import"]:::more -.-> n_app_2edomains_2ebus_2etopis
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

- 이 파일이 쓰는 것: [[app.config]]
- 이 파일을 쓰는 것: [[app.domains.bus.adapter]] · [[app.domains.bus.traffic]] · [[scripts.build_topis_links]] · [[scripts.record_topis]]

## 이 파일을 import하는 테스트

[[tests.conftest]] · [[tests.test_traffic]]

## 쓰는 설정값

`SEOUL_OPEN_API_KEY` · `TOPIS_BASE_URL` · `TOPIS_PAGE_ROWS` · `TOPIS_SNAPSHOT_MAX` · `TOPIS_TIMEOUT` — [[설정값 보기]]

## 주요 정의

- class [`TopisError`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L34)
- def [`wgs_to_tm`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L67)
- def [`tm_to_wgs`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L80)
- def [`mask`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L104)
- def [`parse`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L120)
- class [`TopisClient`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L141)
    - [ready](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L148) · [call](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L151) · [call_all](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L168)
- def [`save_snapshot`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L185)
- def [`list_snapshots`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L195)
- def [`load_snapshot`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/app/domains/bus/topis.py#L209)
- 그 밖에 내부 함수(`_`로 시작) 2개
