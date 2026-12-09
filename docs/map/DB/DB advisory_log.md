---
generated: dispatch-ai-vault
kind: "DB 테이블"
table: "advisory_log"
aliases:
  - "advisory_log"
tags:
  - "dispatch-ai/DB"
  - "layer/저장"
  - "feature/F-04"
  - "feature/F-07"
---

# DB advisory_log

- 모델: [`AdvisoryLog`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/database.py#L39) in [[app.db.database]]
- 기능: [[F-04 규칙 기반 배차 권고]] · [[F-07 권고 검토·이력]]

## 컬럼

| 이름 | 타입 | 설명 |
|---|---|---|
| `id` | `Mapped[int]` |  |
| `domain` | `Mapped[str]` |  |
| `target` | `Mapped[str]` |  |
| `target_date` | `Mapped[datetime]` |  |
| `hour` | `Mapped[int \| None]` |  |
| `predicted` | `Mapped[float \| None]` |  |
| `congestion` | `Mapped[float \| None]` |  |
| `congestion_level` | `Mapped[str]` |  |
| `action` | `Mapped[str]` |  |
| `current_interval` | `Mapped[float \| None]` |  |
| `recommended_interval` | `Mapped[float \| None]` |  |
| `extra_buses` | `Mapped[int \| None]` |  |
| `confidence` | `Mapped[float \| None]` |  |
| `needs_review` | `Mapped[bool]` |  |
| `review_status` | `Mapped[str]` | pending/approved/held/rejected |
| `reviewer` | `Mapped[str]` |  |
| `reviewer_note` | `Mapped[str]` |  |
| `llm` | `Mapped[str]` |  |
| `evidence` | `Mapped[dict \| None]` |  |
| `payload` | `Mapped[dict \| None]` |  |
| `created_at` | `Mapped[datetime]` |  |
| `reviewed_at` | `Mapped[datetime \| None]` |  |

## 이 테이블을 쓰는 저장소 함수

- [`save_advisory`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L44)
- [`_review_counts`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L74)
- [`get_batch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L101)
- [`list_advisories`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L258)
- [`get_advisory`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L276)
- [`review_advisory`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/db/repository.py#L293)

## 이 테이블에 닿는 API

- `POST /api/{domain}/advise` → [[app.api.routes]] [`advise`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L115)
- `GET /api/advisories` → [[app.api.routes]] [`advisories`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L172)
- `GET /api/advisories/batches/{batch_id}` → [[app.api.routes]] [`advisory_batch`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L182)
- `GET /api/advisories/{advisory_id}` → [[app.api.routes]] [`advisory_detail`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L192)
- `POST /api/advisories/{advisory_id}/review` → [[app.api.routes]] [`review`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/api/routes.py#L202)
- `POST /api/bus/advise/all` → [[app.domains.bus.adapter]] [`advise_all`](https://github.com/hyeonmi999/dispatch-ai/blob/7f6832cfbd07bf971889eb5fc287be4bb71ebb58/app/domains/bus/adapter.py#L402)
