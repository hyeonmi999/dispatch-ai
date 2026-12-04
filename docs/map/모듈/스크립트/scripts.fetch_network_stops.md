---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/fetch_network_stops.py"
owners:
  - "오정훈"
features:
  - "F-28"
aliases:
  - "fetch_network_stops.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/F-28"
  - "owner/오정훈"
---

# scripts.fetch_network_stops

> [!info] 이 파일 한눈에
> **하는 일** — 서울 버스 전체 노선의 정류장 목록 수집 (길안내 F-28용)
> **어느 기능의 일부인가** — [[F-28 버스 길안내 (챗봇)]] (오정훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[오정훈]] · 커밋으로 고친 사람 [[오정훈]]

- 원문: [scripts/fetch_network_stops.py](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_network_stops.py) (155줄)
- 계층: [[배치·도구]]
- 기능: [[F-28 버스 길안내 (챗봇)]]
- 고친 사람 (커밋 많은 순): [[오정훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2efetch_5fnetwork_5fstops["fetch_network_stops"]:::me
    n_scripts_2efetch_5fnetwork_5fstops --> n_scripts_2efetch_5froute_5fgeo["fetch_route_geo"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[scripts.fetch_route_geo]]

## 쓰는 설정값

`DATA_GO_KR_API_KEY` · `INTERIM_DIR` · `RAW_DIR` — [[설정값 보기]]

## 주요 정의

- def [`fetch_route`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_network_stops.py#L64)
- def [`has_timing`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_network_stops.py#L82)
- def [`write_routes`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_network_stops.py#L91)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/scripts/fetch_network_stops.py#L104)
- 그 밖에 내부 함수(`_`로 시작) 2개
