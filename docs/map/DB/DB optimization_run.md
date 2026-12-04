---
generated: dispatch-ai-vault
kind: "DB 테이블"
table: "optimization_run"
aliases:
  - "optimization_run"
tags:
  - "dispatch-ai/DB"
  - "layer/저장"
  - "feature/F-13"
  - "feature/F-24"
---

# DB optimization_run

> 전 노선 배차 최적화 1회 실행 (F-13). 결과 이력 보기·가중치만 바꾼 결과 비교에 사용

- 모델: [`OptimizationRun`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L114) in [[app.db.database]]
- 기능: [[F-13 전 노선 배차 최적화 알고리즘]] · [[F-24 최적화·챗봇 이력 DB]]

## 컬럼

| 이름 | 타입 | 설명 |
|---|---|---|
| `id` | `Mapped[int]` |  |
| `domain` | `Mapped[str]` |  |
| `target_date` | `Mapped[datetime]` |  |
| `hours` | `Mapped[list \| None]` | [6, 7, 8, 9] |
| `weights` | `Mapped[dict \| None]` | {"overload": 10, "trips": 1, "change": 0} |
| `method` | `Mapped[str]` |  |
| `status` | `Mapped[str]` |  |
| `solve_seconds` | `Mapped[float \| None]` |  |
| `overcrowded_before` | `Mapped[int \| None]` |  |
| `overcrowded_after` | `Mapped[int \| None]` |  |
| `extra_trips` | `Mapped[int \| None]` |  |
| `kpi` | `Mapped[dict \| None]` |  |
| `plan` | `Mapped[list \| None]` | 노선·시간별 권고 운행횟수 |
| `binding` | `Mapped[list \| None]` | 버스가 모자라 더 못 늘린 곳 |
| `created_at` | `Mapped[datetime]` |  |

## 이 테이블을 쓰는 저장소 함수

- [`save_optimization_run`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L214)
- [`list_optimization_runs`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L244)

## 이 테이블에 닿는 API

- `POST /api/bus/optimize` → [[app.domains.bus.adapter]] [`optimize_dispatch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L425)
- `GET /api/bus/optimize/runs` → [[app.domains.bus.adapter]] [`optimize_runs`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L441)
