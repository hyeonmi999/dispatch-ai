---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/fetch_route_geo.py"
owners:
  - "박성훈"
features:
  - "F-01"
aliases:
  - "fetch_route_geo.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-01"
  - "owner/박성훈"
---

# scripts.fetch_route_geo

> [!info] 이 파일 한눈에
> **하는 일** — 서울 버스 노선 좌표 수집 (공공데이터포털 - 서울특별시 버스노선정보조회)
> **어느 기능의 일부인가** — [[F-01 승차·날씨 데이터 수집]] (초기 구현(공통))
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 초기 구현(공통) · 커밋으로 고친 사람 [[박성훈]]

- 원문: [scripts/fetch_route_geo.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_route_geo.py) (142줄)
- 계층: [[배치·도구]]
- 기능: [[F-01 승차·날씨 데이터 수집]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2efetch_5froute_5fgeo["fetch_route_geo"]:::me
    n_scripts_2efetch_5fnetwork_5fstops["fetch_network_stops"]:::code --> n_scripts_2efetch_5froute_5fgeo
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
- 이 파일을 쓰는 것: [[scripts.fetch_network_stops]]

## 쓰는 설정값

`BUS_ROUTES` · `DATA_GO_KR_API_KEY` · `INTERIM_DIR` · `RAW_DIR` — [[설정값 보기]]

## 주요 정의

- def [`call_api`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_route_geo.py#L31)
- def [`align_stops_to_path`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_route_geo.py#L45)
- def [`build_route_geo`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_route_geo.py#L76)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_route_geo.py#L120)
