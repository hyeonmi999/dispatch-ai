---
generated: dispatch-ai-vault
kind: "모듈"
layer: "배치·도구"
source: "scripts/build_topis_links.py"
owners:
  - "박성훈"
features:
  - "P-9"
aliases:
  - "build_topis_links.py"
tags:
  - "dispatch-ai/모듈"
  - "layer/배치"
  - "feature/P-9"
  - "owner/박성훈"
---

# scripts.build_topis_links

> [!info] 이 파일 한눈에
> **하는 일** — 노선 ↔ TOPIS 링크 대응표 만들기 (이슈 #42 방법 2, docs/plans/park-next.md Task P-9)
> **어느 기능의 일부인가** — [[P-9 실시간 사고·정체 알림]] (박성훈)
> **어디에 있나** — [[배치·도구]]: 서버 밖에서 돌리는 수집·학습·색인·채점·실험 스크립트
> **누가 만들었나** — 기능 담당 [[박성훈]] · 커밋으로 고친 사람 [[박성훈]]

- 원문: [scripts/build_topis_links.py](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/build_topis_links.py) (195줄)
- 계층: [[배치·도구]]
- 기능: [[P-9 실시간 사고·정체 알림]]
- 고친 사람 (커밋 많은 순): [[박성훈]]

## 이웃 그래프 (나를 쓰는 파일 → 나 → 내가 쓰는 파일)

```mermaid
flowchart LR
    n_scripts_2ebuild_5ftopis_5flinks["build_topis_links"]:::me
    n_scripts_2ebuild_5ftopis_5flinks --> n_app_2edomains_2ebus_2edata["bus.data"]:::code
    n_scripts_2ebuild_5ftopis_5flinks --> n_app_2edomains_2ebus_2etopis["bus.topis"]:::code
    n_scripts_2ebuild_5ftopis_5flinks --> n_app_2edomains_2ebus_2etraffic["bus.traffic"]:::code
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

- 이 파일이 쓰는 것: [[app.config]] · [[app.domains.bus.data]] · [[app.domains.bus.topis]] · [[app.domains.bus.traffic]]

## 쓰는 설정값

`INTERIM_DIR` · `TOPIS_DIR` · `TOPIS_LINKS` · `TOPIS_LINK_MAX_ANGLE` · `TOPIS_LINK_MIN_SHARE` · `TOPIS_LINK_NEAR_M` · `TOPIS_MAX_CONCURRENCY` · `TOPIS_ROUTE_LINKS` · `TOPIS_ROUTE_SEGMENTS` — [[설정값 보기]]

## 주요 정의

- def [`fetch_vertices`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/build_topis_links.py#L49)
- def [`bearing`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/build_topis_links.py#L80)
- def [`match_route`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/build_topis_links.py#L84)
- def [`build_segments`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/build_topis_links.py#L114)
- def [`path_length`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/build_topis_links.py#L131)
- def [`main`](https://github.com/hyeonmi999/dispatch-ai/blob/dev/scripts/build_topis_links.py#L135)
